from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseProvider(ABC):
    @abstractmethod
    def health_check(self) -> bool:
        """
        Verify provider availability by making a lightweight request or checking connectivity.
        """
        pass

    @abstractmethod
    def analyze_image(self, image_data: bytes, prompt: str) -> Dict[str, Any]:
        """
        Analyze an image with a text prompt.
        """
        pass

    @abstractmethod
    def generate_text(self, prompt: str, schema: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Generate text response given a prompt.
        """
        pass
