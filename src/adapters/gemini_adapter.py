import os
import json
import google.generativeai as genai
from typing import Dict, Any
from src.ports import LLMPort

    def __init__(self, api_key: str = None, model_name: str = "gemini-2.0-flash-exp"):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is not set.")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(model_name)

    def generate_text(self, prompt: str) -> str:
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            print(f"[Warning] LLM generation failed: {e}")
            return "Description unavailable due to LLM error."

    def generate_structured_json(self, prompt: str, schema: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Generates structured JSON. 
        Note: For robust JSON generation, we enforce the response mime type and prompt structure.
        """
        # If schema is provided, we act as if we are guiding the model (in a real scenario, could use function calling or strict schema mode)
        final_prompt = f"{prompt}\n\nOutput strictly in JSON format."
        if schema:
            final_prompt += f"\nSchema: {json.dumps(schema)}"

        try:
            response = self.model.generate_content(
                final_prompt,
                generation_config=genai.GenerationConfig(
                    response_mime_type="application/json"
                )
            )
            return json.loads(response.text)
        except Exception as e:
            print(f"[Warning] LLM JSON generation failed (using fallback): {e}")
            # Fallback strategy: return empty dict so the caller can decide to use defaults
            return {}
