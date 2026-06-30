import os
import json
import base64
import requests
import time
from io import BytesIO
from typing import Dict, Any, Optional
from PIL import Image
from .base_provider import BaseProvider
from apps.ai_core.exceptions import APIKeyMissingError, ProviderAPIError

class OpenRouterProvider(BaseProvider):
    def __init__(self, model_name: Optional[str] = None, reasoning_enabled: Optional[bool] = None):
        self.model_name = model_name or os.environ.get("OPENROUTER_MODEL") or "openrouter/free"
        self.reasoning_enabled = self._resolve_bool(reasoning_enabled, os.environ.get("OPENROUTER_REASONING_ENABLED", "true"))
        self.http_referer = os.environ.get("OPENROUTER_HTTP_REFERER", "http://localhost:8000")
        self.x_title = os.environ.get("OPENROUTER_TITLE", "NagarNetra")

    @staticmethod
    def _resolve_bool(value: Optional[bool], fallback: str) -> bool:
        if value is not None:
            return bool(value)
        return str(fallback).strip().lower() in {"1", "true", "yes", "on"}

    def get_api_key(self) -> str:
        key = os.environ.get("OPENROUTER_API_KEY")
        if not key:
            raise APIKeyMissingError("OPENROUTER_API_KEY environment variable is missing.")
        return key

    def get_model_name(self) -> str:
        return self.model_name

    def _build_headers(self, key: str) -> Dict[str, str]:
        headers = {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "User-Agent": "NagarNetra/1.0"
        }
        if self.http_referer:
            headers["Referer"] = self.http_referer
        if self.x_title:
            headers["X-Title"] = self.x_title
        return headers

    def _build_payload(self, messages: list, max_tokens: Optional[int] = None) -> Dict[str, Any]:
        payload: Dict[str, Any] = {
            "model": self.get_model_name(),
            "messages": messages
        }
        if self.reasoning_enabled:
            payload["reasoning"] = {"enabled": True}
        if max_tokens is not None:
            payload["max_tokens"] = max_tokens
        return payload

    @staticmethod
    def _detect_image_mime(image_data: bytes) -> str:
        try:
            image = Image.open(BytesIO(image_data))
            fmt = image.format.lower()
            if fmt == 'jpeg' or fmt == 'jpg':
                return 'image/jpeg'
            if fmt == 'png':
                return 'image/png'
            if fmt == 'webp':
                return 'image/webp'
            return f'image/{fmt}'
        except Exception:
            return 'image/jpeg'

    @staticmethod
    def _normalize_response_content(content: Any) -> str:
        if isinstance(content, str):
            return content
        if isinstance(content, dict):
            return json.dumps(content)
        if isinstance(content, list):
            parts = []
            for item in content:
                if isinstance(item, str):
                    parts.append(item)
                elif isinstance(item, dict):
                    if 'text' in item:
                        parts.append(str(item['text']))
                    elif 'content' in item:
                        parts.append(str(item['content']))
                    else:
                        parts.append(json.dumps(item))
                else:
                    parts.append(str(item))
            return '\n'.join(parts)
        return str(content)

    @staticmethod
    def _extract_response_message(res_json: Dict[str, Any]) -> Dict[str, Any]:
        message = res_json.get("choices", [{}])[0].get("message", {})
        content = message.get("content", "")
        return {
            "text": OpenRouterProvider._normalize_response_content(content),
            "reasoning_details": message.get("reasoning_details")
        }

    def health_check(self) -> bool:
        try:
            key = self.get_api_key()
            url = "https://openrouter.ai/api/v1/chat/completions"
            headers = self._build_headers(key)
            payload = self._build_payload([{"role": "user", "content": "ping"}], max_tokens=5)
            res = requests.post(url, json=payload, headers=headers, timeout=10)
            return res.status_code == 200
        except Exception:
            return False

    def analyze_image(self, image_data: bytes, prompt: str) -> Dict[str, Any]:
        key = self.get_api_key()
        url = "https://openrouter.ai/api/v1/chat/completions"
        headers = self._build_headers(key)
        
        b64_image = base64.b64encode(image_data).decode('utf-8')
        mime_type = self._detect_image_mime(image_data)
        payload = self._build_payload([
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:{mime_type};base64,{b64_image}"
                        }
                    }
                ]
            }
        ])
        
        t0 = time.time()
        try:
            res = requests.post(url, json=payload, headers=headers, timeout=30)
            latency = time.time() - t0
            if res.status_code != 200:
                raise ProviderAPIError(f"OpenRouter API returned status {res.status_code}: {res.text}")
                
            res_json = res.json()
            extracted = self._extract_response_message(res_json)
            return {
                "success": True,
                "provider": "OpenRouter",
                "model": self.get_model_name(),
                "text": extracted["text"],
                "reasoning_details": extracted["reasoning_details"],
                "latency": latency
            }
        except Exception as e:
            if isinstance(e, (APIKeyMissingError, ProviderAPIError)):
                raise e
            raise ProviderAPIError(f"OpenRouter connection failed: {str(e)}")

    def generate_text(self, prompt: str, schema: Dict[str, Any] = None) -> Dict[str, Any]:
        key = self.get_api_key()
        url = "https://openrouter.ai/api/v1/chat/completions"
        headers = self._build_headers(key)
        
        payload = self._build_payload([{"role": "user", "content": prompt}])
        
        t0 = time.time()
        try:
            res = requests.post(url, json=payload, headers=headers, timeout=30)
            latency = time.time() - t0
            if res.status_code != 200:
                raise ProviderAPIError(f"OpenRouter API returned status {res.status_code}: {res.text}")
                
            res_json = res.json()
            extracted = self._extract_response_message(res_json)
            return {
                "success": True,
                "provider": "OpenRouter",
                "model": self.get_model_name(),
                "text": extracted["text"],
                "reasoning_details": extracted["reasoning_details"],
                "latency": latency
            }
        except Exception as e:
            if isinstance(e, (APIKeyMissingError, ProviderAPIError)):
                raise e
            raise ProviderAPIError(f"OpenRouter connection failed: {str(e)}")
