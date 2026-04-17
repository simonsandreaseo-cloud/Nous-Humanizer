from abc import ABC, abstractmethod
from typing import Optional, List
import time
import random

class ILLMClient(ABC):
    @abstractmethod
    async def generate_content(self, prompt: str, system_instruction: str) -> str:
        """Generates content using the LLM."""
        pass

class GeminiClient(ILLMClient):
    def __init__(self, api_key: str, model_name: str = "gemini-1.5-flash"):
        self.api_key = api_key
        self.model_name = model_name
        # In a real implementation, we would initialize the google-generativeai client here
        # import google.generativeai as genai
        # genai.configure(api_key=self.api_key)
        # self.model = genai.GenerativeModel(model_name)

    async def generate_content(self, prompt: str, system_instruction: str) -> str:
        # Implementation of exponential backoff for rate limits
        max_retries = 5
        base_delay = 1
        
        for attempt in range(max_retries):
            try:
                # Simulating Gemini API call
                # response = await self.model.generate_content_async(
                #     prompt, 
                #     system_instruction=system_instruction
                # )
                # return response.text
                
                # MOCK for now since we are in theoretical mode
                return f"[Humanized Version of]: {prompt[:50]}... (AI processed content)"
                
            except Exception as e:
                if "429" in str(e) and attempt < max_retries - 1:
                    delay = (base_delay * 2 ** attempt) + random.uniform(0, 1)
                    time.sleep(delay)
                    continue
                raise e
        
        raise Exception("Max retries exceeded for LLM API")
