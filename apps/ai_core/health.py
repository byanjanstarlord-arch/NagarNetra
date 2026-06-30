from typing import Dict, Any
import time
from apps.ai_core.models import AIProvider
from apps.ai_core.providers.gemini import GeminiProvider
from apps.ai_core.providers.openrouter import OpenRouterProvider
from apps.ai_core.providers.groq import GroqProvider

class AIHealthMonitor:
    @staticmethod
    def get_provider_adapter(name: str, model_name: str = None):
        """
        Instantiates appropriate adapter for a provider name.
        """
        adapters = {
            "Gemini": GeminiProvider,
            "OpenRouter": OpenRouterProvider,
            "Groq": GroqProvider
        }
        adapter_cls = adapters.get(name)
        if adapter_cls:
            if name == "OpenRouter":
                return adapter_cls(model_name=model_name)
            return adapter_cls()
        return None

    @staticmethod
    def check_providers_health() -> Dict[str, str]:
        """
        Queries all registered providers and updates their health status in the DB.
        """
        # Ensure default providers are populated
        from apps.ai_core.router import AIRouter
        AIRouter.initialize_default_providers()

        providers = AIProvider.objects.all()
        health_report = {}

        for prov in providers:
            adapter = AIHealthMonitor.get_provider_adapter(prov.name, prov.model_name)
            if not adapter:
                prov.health_status = 'Down'
                prov.save()
                health_report[prov.name] = 'Down'
                continue

            t0 = time.time()
            is_healthy = adapter.health_check()
            latency = time.time() - t0

            if is_healthy:
                prov.health_status = 'Healthy'
                # Update rolling average latency
                if prov.average_latency == 0.0:
                    prov.average_latency = latency
                else:
                    prov.average_latency = (float(prov.average_latency) * 0.8) + (latency * 0.2)
            else:
                prov.health_status = 'Down'
                prov.daily_failure_count += 1

            prov.save()
            health_report[prov.name] = prov.health_status

        return health_report
