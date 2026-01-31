import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

class LLMClient:
    def __init__(self):
        self.api_key = os.getenv("LLM_API_KEY")
        self.base_url = os.getenv("LLM_BASE_URL", "https://api.openai.com/v1")
        self.model = os.getenv("LLM_MODEL", "gpt-3.5-turbo")

        if not self.api_key:
            raise ValueError("LLM_API_KEY not found in environment variables")

        self.client = OpenAI(api_key=self.api_key, base_url=self.base_url)

    def chat(self, messages, tools=None):
        """
        Wrapper for chat completion.
        """
        params = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.7,
        }
        if tools:
            params["tools"] = tools
            params["tool_choice"] = "auto"

        return self.client.chat.completions.create(**params)

# Simple singleton or factory if needed
_instance = None

def get_llm_client():
    global _instance
    if _instance is None:
        _instance = LLMClient()
    return _instance
