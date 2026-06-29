import hashlib
from django.core.cache import cache
from typing import Dict, Any, Optional

class AICache:
    @staticmethod
    def generate_hash(data: bytes) -> str:
        """
        Generates MD5 hex hash of byte data.
        """
        return hashlib.md5(data).hexdigest()

    @staticmethod
    def get_cache_key(task_type: str, image_data: Optional[bytes], prompt: str, provider_name: str) -> str:
        """
        Constructs unique cache key based on task parameters.
        """
        image_hash = AICache.generate_hash(image_data) if image_data else "no-image"
        prompt_hash = AICache.generate_hash(prompt.encode('utf-8'))
        return f"ai_cache:{task_type}:{provider_name}:{image_hash}:{prompt_hash}"

    @staticmethod
    def get(task_type: str, image_data: Optional[bytes], prompt: str, provider_name: str) -> Optional[Dict[str, Any]]:
        """
        Fetches response from cache if it exists.
        """
        key = AICache.get_cache_key(task_type, image_data, prompt, provider_name)
        return cache.get(key)

    @staticmethod
    def set(task_type: str, image_data: Optional[bytes], prompt: str, provider_name: str, response_data: Dict[str, Any], ttl_seconds: int = 86400) -> None:
        """
        Stores response in cache with configurable TTL (default 24 hours).
        """
        key = AICache.get_cache_key(task_type, image_data, prompt, provider_name)
        cache.set(key, response_data, timeout=ttl_seconds)
