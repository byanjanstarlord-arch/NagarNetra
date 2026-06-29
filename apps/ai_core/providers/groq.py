import os
import base64
import requests
import time
from typing import Dict, Any
from .base_provider import BaseProvider
from apps.ai_core.exceptions import APIKeyMissingError, ProviderAPIError

class GroqProvider(BaseProvider):
    def get_api_key(self) -> str:
        key = os.environ.get("GROQ_API_KEY")
        if not key:
            raise APIKeyMissingError("GROQ_API_KEY environment variable is missing.")
        return key

    def health_check(self) -> bool:
        try:
            key = self.get_api_key()
            url = "https://api.groq.com/openai/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json"
            }
            payload = {
                "model": "llama3-8b-8192",
                "messages": [{"role": "user", "content": "ping"}],
                "max_tokens": 5
            }
            res = requests.post(url, json=payload, headers=headers, timeout=10)
            return res.status_code == 200
        except Exception:
            return False

    def analyze_image(self, image_data: bytes, prompt: str) -> Dict[str, Any]:
        """
        Groq supports Vision via Llama-3.2-11b-vision-preview.
        """
        key = self.get_api_key()
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        }
        
        b64_image = base64.b64encode(image_data).decode('utf-8')
        payload = {
            "model": "llama-3.2-11b-vision-preview",
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{b64_image}"
                            }
                        }
                    ]
                }
            ]
        }
        
        t0 = time.time()
        try:
            res = requests.post(url, json=payload, headers=headers, timeout=30)
            latency = time.time() - t0
            if res.status_code != 200:
                raise ProviderAPIError(f"Groq API returned status {res.status_code}: {res.text}")
                
            res_json = res.json()
            text_response = res_json['choices'][0]['message']['content']
            return {
                "success": True,
                "provider": "Groq",
                "model": "llama-3.2-11b-vision-preview",
                "text": text_response,
                "latency": latency
            }
        except Exception as e:
            if isinstance(e, (APIKeyMissingError, ProviderAPIError)):
                raise e
            raise ProviderAPIError(f"Groq connection failed: {str(e)}")

    def generate_text(self, prompt: str, schema: Dict[str, Any] = None) -> Dict[str, Any]:
        key = self.get_api_key()
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "llama3-8b-8192",
            "messages": [{"role": "user", "content": prompt}]
        }
        
        t0 = time.time()
        try:
            res = requests.post(url, json=payload, headers=headers, timeout=30)
            latency = time.time() - t0
            if res.status_code != 200:
                raise ProviderAPIError(f"Groq API returned status {res.status_code}: {res.text}")
                
            res_json = res.json()
            text_response = res_json['choices'][0]['message']['content']
            return {
                "success": True,
                "provider": "Groq",
                "model": "llama3-8b-8192",
                "text": text_response,
                "latency": latency
            }
        except Exception as e:
            if isinstance(e, (APIKeyMissingError, ProviderAPIError)):
                raise e
            raise ProviderAPIError(f"Groq connection failed: {str(e)}")
