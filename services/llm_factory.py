from abc import ABC, abstractmethod
import os
import google.generativeai as genai
from openai import OpenAI
from anthropic import Anthropic

class LLMProvider(ABC):
    @abstractmethod
    def generate_story(self, prompt: str) -> str:
        """Generates a story based on the prompt."""
        pass

class GeminiProvider(LLMProvider):
    def __init__(self):
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY is missing")
        genai.configure(api_key=api_key)
        # Using the Flash model as verified
        self.model = genai.GenerativeModel('gemini-3-flash-preview')

    def generate_story(self, prompt: str) -> str:
        try:
            response = self.model.generate_content(prompt)
            # Check for blocked content or empty response
            if response.text:
                return response.text
            return "Error: No content generated (safety block?)."
        except Exception as e:
            raise Exception(f"Gemini Error: {str(e)}")

class OpenAIProvider(LLMProvider):
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY is missing")
        self.client = OpenAI(api_key=api_key)

    def generate_story(self, prompt: str) -> str:
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a creative storyteller for children."},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"OpenAI Error: {str(e)}")

class ClaudeProvider(LLMProvider):
    def __init__(self):
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY is missing")
        self.client = Anthropic(api_key=api_key)

    def generate_story(self, prompt: str) -> str:
        try:
            message = self.client.messages.create(
                model="claude-3-opus-20240229",
                max_tokens=1000,
                system="You are a creative storyteller for children.",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            # Claude returns a list of content blocks
            return message.content[0].text
        except Exception as e:
            raise Exception(f"Claude Error: {str(e)}")

class MockProvider(LLMProvider):
    """Fallback provider for testing without keys."""
    def generate_story(self, prompt: str) -> str:
        return "Once upon a time, a mock story was generated because no API key was found. The end."

def get_llm_provider() -> LLMProvider:
    provider_name = os.getenv("LLM_PROVIDER", "gemini").lower()
    
    if provider_name == "openai":
        return OpenAIProvider()
    elif provider_name == "claude":
        return ClaudeProvider()
    elif provider_name == "gemini":
        return GeminiProvider()
    else:
        # Fallback to Mock or raise error?
        # For now, stick to Gemini as safe default or raise
        raise ValueError(f"Unknown LLM Provider: {provider_name}")
