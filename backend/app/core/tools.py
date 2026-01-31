from langchain_core.tools import tool

@tool
def search_web(query: str) -> str:
    """
    Simulates a web search engine. Use this tool to find information about current events or specific facts.
    """
    # In a real app, this would call Google/DuckDuckGo API.
    # For demo, we return mock data or simple answers.
    query_lower = query.lower()
    if "president" in query_lower or "ceo" in query_lower:
        return "Search Result: The current CEO of Google is Sundar Pichai. The President of the US is Joe Biden (as of 2024)."
    if "weather" in query_lower:
        return "Search Result: The weather in Tokyo is currently 15°C and sunny."
    if "python" in query_lower:
        return "Search Result: Python is a high-level, general-purpose programming language."
    
    return f"Search Result: Found standard information about '{query}'. It is a very interesting topic."

@tool
def calculator(expression: str) -> str:
    """
    Useful for performing mathematical calculations. Input should be a mathematical expression string like '2 + 2'.
    """
    try:
        # Security warning: eval is dangerous in prod, use numexpr or ast parsing for safety!
        # For this local demo, we'll keep it simple but restricted.
        allowed_chars = "0123456789+-*/(). "
        if not all(c in allowed_chars for c in expression):
            return "Error: Invalid characters in expression."
        return str(eval(expression))
    except Exception as e:
        return f"Error: {str(e)}"

# List of tools for the agent to use
available_tools = [search_web, calculator]
