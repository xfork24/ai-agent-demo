from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage
from langgraph.graph import StateGraph, END
from app.core.llm import get_llm_client
from app.core.memory import get_memory_manager
from app.core.tools import available_tools
import operator

# Define the state for our agent graph
class AgentState(TypedDict):
    """State of the agent graph"""
    messages: Annotated[Sequence[BaseMessage], operator.add]
    memory_context: str
    
class GraphAgent:
    def __init__(self):
        self.llm = get_llm_client()
        self.memory = get_memory_manager()
        self.tools = available_tools
        self.max_iterations = 5
        
        # Bind tools to LLM - convert to OpenAI-compatible format
        self.llm_with_tools = self._bind_tools_to_llm()
        
        # Build the graph
        self.graph = self._build_graph()
        
    def _bind_tools_to_llm(self):
        """Bind tools to the LLM client"""
        # Convert LangChain tools to OpenAI function format
        tools_schema = []
        for tool in self.tools:
            tools_schema.append({
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query" if tool.name == "search_web" else "expression": {
                                "type": "string",
                                "description": tool.description
                            }
                        },
                        "required": ["query" if tool.name == "search_web" else "expression"]
                    }
                }
            })
        return tools_schema
    
    def _retrieve_memory(self, state: AgentState) -> AgentState:
        """Retrieve relevant memories for the user's query"""
        # Get the last human message
        human_messages = [msg for msg in state["messages"] if isinstance(msg, HumanMessage)]
        if human_messages:
            query = human_messages[-1].content
            memories = self.memory.search_memory(query)
            memory_context = "\n".join([f"- {m}" for m in memories]) if memories else "No relevant memories found."
            
            # Store user query in memory
            self.memory.add_memory(f"User: {query}")
        else:
            memory_context = "No context available."
        
        return {"memory_context": memory_context}
    
    def _call_model(self, state: AgentState) -> AgentState:
        """Call the LLM with tool binding"""
        messages = state["messages"]
        memory_context = state.get("memory_context", "")
        
        # Prepare system message with memory context
        system_message = f"""You are a helpful AI assistant with access to tools. Use them when needed to answer questions accurately.

Context from Memory:
{memory_context}

When you need to use a tool, the system will call it for you. When you have the final answer, respond directly without using tools."""
        
        # Convert messages to OpenAI format
        openai_messages = [{"role": "system", "content": system_message}]
        
        for msg in messages:
            if isinstance(msg, HumanMessage):
                openai_messages.append({"role": "user", "content": msg.content})
            elif isinstance(msg, AIMessage):
                message_dict = {"role": "assistant", "content": msg.content or ""}
                # Add tool calls if present
                if hasattr(msg, 'additional_kwargs') and 'tool_calls' in msg.additional_kwargs:
                    message_dict["tool_calls"] = msg.additional_kwargs['tool_calls']
                openai_messages.append(message_dict)
            elif isinstance(msg, ToolMessage):
                openai_messages.append({
                    "role": "tool",
                    "tool_call_id": msg.tool_call_id,
                    "content": msg.content
                })
        
        # Call LLM with tools
        response = self.llm.chat(
            messages=openai_messages,
            tools=self._bind_tools_to_llm()
        )
        
        ai_message = response.choices[0].message
        
        # Convert to LangChain message format
        if ai_message.tool_calls:
            # LLM wants to use tools
            lc_message = AIMessage(
                content=ai_message.content or "",
                additional_kwargs={"tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments
                        }
                    } for tc in ai_message.tool_calls
                ]}
            )
        else:
            # Final answer
            lc_message = AIMessage(content=ai_message.content)
        
        return {"messages": [lc_message]}
    
    def _execute_tools(self, state: AgentState) -> AgentState:
        """Execute the tools requested by the LLM"""
        last_message = state["messages"][-1]
        
        tool_messages = []
        
        if hasattr(last_message, 'additional_kwargs') and 'tool_calls' in last_message.additional_kwargs:
            import json
            
            for tool_call in last_message.additional_kwargs['tool_calls']:
                tool_name = tool_call['function']['name']
                tool_args = json.loads(tool_call['function']['arguments'])
                
                # Find and execute the tool
                tool_func = None
                for tool in self.tools:
                    if tool.name == tool_name:
                        tool_func = tool
                        break
                
                if tool_func:
                    try:
                        # Get the argument (either 'query' or 'expression')
                        arg_value = tool_args.get('query') or tool_args.get('expression', '')
                        result = tool_func.invoke(arg_value)
                    except Exception as e:
                        result = f"Error executing tool: {e}"
                else:
                    result = f"Tool {tool_name} not found"
                
                # Create tool message
                tool_message = ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call['id']
                )
                tool_messages.append(tool_message)
        
        return {"messages": tool_messages}
    
    def _should_continue(self, state: AgentState) -> str:
        """Determine if we should continue or end"""
        last_message = state["messages"][-1]
        
        # If the last message has tool calls, continue to execute tools
        if hasattr(last_message, 'additional_kwargs') and 'tool_calls' in last_message.additional_kwargs:
            return "continue"
        
        # Otherwise, we're done
        return "end"
    
    def _build_graph(self) -> StateGraph:
        """Build the LangGraph state graph"""
        workflow = StateGraph(AgentState)
        
        # Add nodes
        workflow.add_node("retrieve_memory", self._retrieve_memory)
        workflow.add_node("agent", self._call_model)
        workflow.add_node("tools", self._execute_tools)
        
        # Set entry point
        workflow.set_entry_point("retrieve_memory")
        
        # Add edges
        workflow.add_edge("retrieve_memory", "agent")
        
        # Add conditional edges from agent
        workflow.add_conditional_edges(
            "agent",
            self._should_continue,
            {
                "continue": "tools",
                "end": END
            }
        )
        
        # After tools, go back to agent
        workflow.add_edge("tools", "agent")
        
        # Compile the graph
        return workflow.compile()
    
    def run(self, user_input: str) -> str:
        """Run the agent with the given user input"""
        print(f"--- Starting LangGraph Agent for: {user_input} ---")
        
        # Initialize state
        initial_state = {
            "messages": [HumanMessage(content=user_input)],
            "memory_context": ""
        }
        
        # Run the graph
        try:
            final_state = self.graph.invoke(initial_state)
            
            # Get the final response
            last_message = final_state["messages"][-1]
            
            if isinstance(last_message, AIMessage):
                response = last_message.content
                # Store agent response in memory
                self.memory.add_memory(f"Agent: {response}")
                return response
            else:
                return "Unable to generate a response."
                
        except Exception as e:
            print(f"Error in graph execution: {e}")
            import traceback
            traceback.print_exc()
            return f"Error: {str(e)}"
