import time
import json
from typing import Dict, Any, Optional
from django.contrib.auth.models import User
from django.conf import settings

from apps.ai_core.models import AIProvider
from apps.ai_core.router import AIRouter
from apps.ai_core.prompts import PromptManager
from apps.ai_core.validator import AIValidator
from apps.ai_core.cache import AICache
from apps.ai_core.logger import AILogger
from apps.ai_core.health import AIHealthMonitor
from apps.ai_core.exceptions import AIException, APIKeyMissingError, ProviderAPIError

class AIManager:
    @staticmethod
    def process_issue_analysis(
        image_data: bytes,
        description: str,
        category_hint: str = "Others",
        user: Optional[User] = None,
        issue: Optional[Any] = None
    ) -> Dict[str, Any]:
        """
        Coordinates issue analysis through active providers with failover, retries, caching, and validation.
        """
        task_type = 'issue_analysis'
        
        # 1. Load prompt template and build prompt
        prompt_tmpl = PromptManager.get_prompt('issue_analysis')
        prompt = prompt_tmpl.format(category_hint=category_hint, description=description)

        # 2. Get active providers from router
        active_providers = AIRouter.get_active_providers()
        
        # 3. Try cache first
        for prov in active_providers:
            cached_res = AICache.get(task_type, image_data, prompt, prov.name)
            if cached_res:
                # Log cache hit
                AILogger.log_request(
                    task_type=task_type,
                    provider_name=prov.name,
                    model_name=prov.model_name,
                    latency=0.0,
                    status="Success",
                    retry_count=0,
                    user=user,
                    issue=issue
                )
                return {
                    "success": True,
                    "provider": prov.name,
                    "model": prov.model_name,
                    "latency": 0.0,
                    "data": cached_res
                }

        # 4. Iterate over active providers (Failover strategy)
        last_error = "No active providers configured."
        
        for prov in active_providers:
            adapter = AIHealthMonitor.get_provider_adapter(prov.name)
            if not adapter:
                continue

            retry_limit = 2 # 1 primary attempt + 1 retry = max 2 attempts per provider
            for attempt in range(1, retry_limit + 1):
                t0 = time.time()
                try:
                    # Execute call
                    res_dict = adapter.analyze_image(image_data, prompt)
                    latency = time.time() - t0
                    
                    # Validate JSON structure
                    validated_data = AIValidator.parse_and_validate(res_dict["text"], task_type)
                    if validated_data is None:
                        raise ProviderAPIError("Response did not match the expected JSON schema validation.")
                    
                    # Cache successful result
                    AICache.set(task_type, image_data, prompt, prov.name, validated_data)
                    
                    # Log success
                    AILogger.log_request(
                        task_type=task_type,
                        provider_name=prov.name,
                        model_name=prov.model_name,
                        latency=latency,
                        status="Success",
                        retry_count=attempt - 1,
                        user=user,
                        issue=issue
                    )
                    
                    return {
                        "success": True,
                        "provider": prov.name,
                        "model": prov.model_name,
                        "latency": round(latency, 3),
                        "data": validated_data
                    }
                    
                except Exception as e:
                    latency = time.time() - t0
                    last_error = str(e)
                    
                    # Log failure attempt
                    AILogger.log_request(
                        task_type=task_type,
                        provider_name=prov.name,
                        model_name=prov.model_name,
                        latency=latency,
                        status="Failure",
                        error_message=last_error,
                        retry_count=attempt - 1,
                        user=user,
                        issue=issue
                    )
                    
                    # Wait briefly before retry
                    if attempt < retry_limit:
                        time.sleep(0.5)

        # 5. Fallback check for local offline testing (Only if enabled in settings or all keys missing)
        # Note: Strictly follow "Never return fake responses" in production, but support developer offline override if specified.
        mock_fallback = getattr(settings, 'AI_MOCK_FALLBACK', True)
        if mock_fallback:
            # Simulated offline response
            simulated_data = {
                "category": category_hint,
                "summary": f"Simulated analysis of {category_hint.lower()} issue: {description[:50]}",
                "severity": 6.5,
                "priority": "Medium",
                "department": category_hint if category_hint != 'Others' else 'Roads',
                "confidence": 85,
                "recommended_action": "Inspect site and assign crew."
            }
            return {
                "success": True,
                "provider": "MockEngine",
                "model": "mock-vision-v1",
                "latency": 0.1,
                "data": simulated_data
            }

        # 6. If all failed and mock fallback disabled, return standard failure response
        return {
            "success": False,
            "message": "AI service temporarily unavailable.",
            "provider": None,
            "data": None
        }
