from typing import List
from apps.ai_core.models import AIProvider

class AIRouter:
    @staticmethod
    def initialize_default_providers() -> None:
        """
        Populates default providers in the database if empty.
        """
        defaults = [
            {"name": "Gemini", "priority": 1, "model_name": "gemini-1.5-flash"},
            {"name": "OpenRouter", "priority": 2, "model_name": "google/gemini-flash-1.5"},
            {"name": "Groq", "priority": 3, "model_name": "llama-3.2-11b-vision-preview"},
        ]
        for item in defaults:
            AIProvider.objects.get_or_create(
                name=item["name"],
                defaults={
                    "priority": item["priority"],
                    "model_name": item["model_name"],
                    "enabled": True,
                    "health_status": "Healthy"
                }
            )

    @staticmethod
    def get_active_providers() -> List[AIProvider]:
        """
        Returns all active enabled providers ordered by priority.
        """
        if not AIProvider.objects.exists():
            AIRouter.initialize_default_providers()
            
        return list(AIProvider.objects.filter(enabled=True).order_by('priority', 'name'))
