from app.core.llm import get_llm_client
from app.core.memory import get_memory_manager
from app.core.tools import available_tools
import re
import json

class ManualAgent:
    def __init__(self):
        self.llm = get_llm_client()
        self.memory = get_memory_manager()
        self.tools = {t.name: t for t in available_tools}
        self.max_loops = 5

    def format_tools(self):
        tool_desc = []
        for name, tool in self.tools.items():
            tool_desc.append(f"{name}: {tool.description}")
        return "\n".join(tool_desc)

    def format_tool_names(self):
        return ", ".join(self.tools.keys())

    def run(self, user_input: str):
        # 1. Retrieve Memory
        memories = self.memory.search_memory(user_input)
        memory_context = "\n".join([f"- {m}" for m in memories]) if memories else "No relevant memories found."

        # 2. Add User Input to Memory (for future)
        # We store it *now* or *after*? Storing user query now is fine.
        self.memory.add_memory(f"User: {user_input}")

        # 3. Construct System Prompt
        system_prompt = f"""Answer the following questions as best you can. You have access to the following tools:

{self.format_tools()}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{self.format_tool_names()}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Context from Memory:
{memory_context}

Question: {user_input}
"""
        
        conversation_history = system_prompt
        loop_count = 0
        
        print(f"--- Starting ReAct Loop for: {user_input} ---")

        while loop_count < self.max_loops:
            loop_count += 1
            
            # Call LLM
            # For this manual loop, we use a simple generic completion/chat with "stop" sequences if possible, 
            # but since we are using ChatCompletion, we just append to messages.
            # Actually, the ReAct prompt is typically a single completion. 
            # But Chat models are finicky with raw text prompts. 
            # We'll use a User message containing the whole prompt for simplicity, as it's the most robust way for "Text Completion" style prompting on Chat models without specific tool binding.
            
            messages = [{"role": "user", "content": conversation_history}]
            
            # We assume the LLM follows instructions. 
            # In a real "manual" implementation, successful parsing is key.
            response = self.llm.chat(messages=messages)
            llm_output = response.choices[0].message.content
            
            print(f"Loop {loop_count} Output: {llm_output}")
            
            # Helper to stream/save thought process could go here
            
            # Check for Final Answer
            if "Final Answer:" in llm_output:
                final_ans = llm_output.split("Final Answer:")[-1].strip()
                self.memory.add_memory(f"Agent: {final_ans}")
                return final_ans
            
            # Parser: Look for Action: ... Action Input: ...
            # Regex or simple string split
            # We support multiple actions or just one? ReAct usually one per step.
            
            action_match = re.search(r"Action:\s*(.*?)\n", llm_output)
            action_input_match = re.search(r"Action Input:\s*(.*)", llm_output)
            
            if action_match and action_input_match:
                action_name = action_match.group(1).strip()
                action_input = action_input_match.group(1).strip()
                
                # Execute Tool
                if action_name in self.tools:
                    tool_func = self.tools[action_name]
                    # LangChain tools use .run or similar, but our wrapper is simple. 
                    # If using @tool decorator, it creates a BaseTool.
                    try:
                        observation = tool_func.invoke(action_input)
                    except Exception as e:
                        observation = f"Error executing tool: {e}"
                else:
                    observation = f"Error: Tool '{action_name}' not found."
                
                # Append to conversation
                # We need to append the LLM's output + Observation
                conversation_history += f"\n{llm_output}\nObservation: {observation}\n"
                
            else:
                # If no action found, but no Final Answer, the agent might be just thinking or failed format.
                # We append and let it try again or force it.
                conversation_history += f"\n{llm_output}\nObservation: Invalid format. Please provide Action and Action Input or Final Answer.\n"

        return "Agent timed out or got stuck in a loop."
