import os
import base64
import requests
import time
from typing import Dict, Any
from .base_provider import BaseProvider
from apps.ai_core.exceptions import APIKeyMissingError, ProviderAPIError

class GeminiProvider(BaseProvider):
    def get_api_key(self) -> str:
        key = os.environ.get("GEMINI_API_KEY")
        if not key:
            raise APIKeyMissingError("GEMINI_API_KEY environment variable is missing.")
        return key

    def _get_model_name(self) -> str:
        return os.environ.get("GEMINI_MODEL", "models/gemini-2.5-flash")

    def _format_model_path(self, model_name: str) -> str:
        if model_name.startswith("models/"):
            return model_name
        return f"models/{model_name}"

    def health_check(self) -> bool:
        """
        Verify provider availability by making a lightweight request.
        """
        try:
            key = self.get_api_key()
            model_name = self._format_model_path(self._get_model_name())
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name.split('/')[-1]}:generateContent?key={key}"
            headers = {"Content-Type": "application/json"}
            payload = {
                "contents": [{"parts": [{"text": "ping"}]}],
                "generationConfig": {"maxOutputTokens": 5}
            }
            res = requests.post(url, json=payload, headers=headers, timeout=10)
            return res.status_code == 200
        except Exception:
            return False

    def analyze_image(self, image_data: bytes, prompt: str) -> Dict[str, Any]:
        """
        Send image and prompt to Gemini Vision endpoint.
        """
        key = self.get_api_key()
        model_name = self._format_model_path(self._get_model_name())
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name.split('/')[-1]}:generateContent?key={key}"
        headers = {"Content-Type": "application/json"}
        
        b64_image = base64.b64encode(image_data).decode('utf-8')
        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt},
                        {
                            "inlineData": {
                                "mimeType": "image/jpeg",
                                "data": b64_image
                            }
                        }
                    ]
                }
            ],
            "generationConfig": {
                "responseMimeType": "application/json"
            }
        }
        
        t0 = time.time()
        try:
            res = requests.post(url, json=payload, headers=headers, timeout=30)
            latency = time.time() - t0
            if res.status_code != 200:
                raise ProviderAPIError(f"Gemini API returned status {res.status_code}: {res.text}")
                
            res_json = res.json()
            text_response = res_json['candidates'][0]['content']['parts'][0]['text']
            return {
                "success": True,
                "provider": "Gemini",
                "model": "gemini-1.5-flash",
                "text": text_response,
                "latency": latency
            }
        except Exception as e:
            if isinstance(e, (APIKeyMissingError, ProviderAPIError)):
                raise e
            raise ProviderAPIError(f"Gemini connection failed: {str(e)}")

    def generate_text(self, prompt: str, schema: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Send text generation prompt to Gemini endpoint.
        """
        key = self.get_api_key()
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={key}"
        headers = {"Content-Type": "application/json"}
        
        payload = {
            "contents": [
                {
                    "parts": [{"text": prompt}]
                }
            ],
            "generationConfig": {
                "responseMimeType": "application/json"
            }
        }
        
        t0 = time.time()
        try:
            res = requests.post(url, json=payload, headers=headers, timeout=30)
            latency = time.time() - t0
            if res.status_code != 200:
                raise ProviderAPIError(f"Gemini API returned status {res.status_code}: {res.text}")
                
            res_json = res.json()
            text_response = res_json['candidates'][0]['content']['parts'][0]['text']
            return {
                "success": True,
                "provider": "Gemini",
                "model": "gemini-1.5-flash",
                "text": text_response,
                "latency": latency
            }
        except Exception as e:
            if isinstance(e, (APIKeyMissingError, ProviderAPIError)):
                raise e
            raise ProviderAPIError(f"Gemini connection failed: {str(e)}")
