from django.test import TestCase
from django.conf import settings
from apps.ai_core.prompts import PromptManager
from apps.ai_core.validator import AIValidator
from apps.ai_core.cache import AICache
from apps.ai_core.router import AIRouter
from apps.ai_core.manager import AIManager
from apps.ai_core.models import AIProvider
import json
import os
from unittest.mock import patch, Mock

class AICoreTestCase(TestCase):
    def setUp(self):
        # Ensure default providers are populated
        AIRouter.initialize_default_providers()

    def test_prompt_manager_loads_files(self):
        """
        Verify prompt manager returns text content.
        """
        prompt = PromptManager.get_prompt("issue_analysis")
        self.assertTrue(len(prompt) > 0)
        self.assertIn("{category_hint}", prompt)

    def test_validator_cleans_and_parses_markdown_blocks(self):
        """
        Verify response parser cleans markdown JSON blocks successfully.
        """
        raw_llm_output = """```json
{
  "category": "Road Damage",
  "summary": "Pothole hazard",
  "severity": 8.5,
  "priority": "High",
  "department": "Public Works Dept (PWD)",
  "confidence": 95,
  "recommended_action": "Fill pothole"
}
```"""
        parsed = AIValidator.parse_and_validate(raw_llm_output, 'issue_analysis')
        self.assertIsNotNone(parsed)
        self.assertEqual(parsed["category"], "Road Damage")
        self.assertEqual(parsed["confidence"], 95)
        self.assertEqual(parsed["severity"], 8.5)

    def test_cache_get_and_set(self):
        """
        Verify cache manager saves and fetches values.
        """
        task = "test_task"
        image_bytes = b"dummy_img_data"
        prompt = "Hello AI"
        provider = "Gemini"
        value = {"result": "success"}

        AICache.set(task, image_bytes, prompt, provider, value)
        cached = AICache.get(task, image_bytes, prompt, provider)
        self.assertEqual(cached, value)

    def test_router_returns_active_ordered_list(self):
        """
        Verify router retrieves enabled providers.
        """
        providers = AIRouter.get_active_providers()
        self.assertEqual(len(providers), 3)
        self.assertEqual(providers[0].name, "Gemini")

    def test_manager_returns_service_unavailable_when_providers_fail(self):
        """
        Verify manager returns a standardized failure response when no provider can complete analysis.
        """
        with patch("apps.ai_core.router.AIRouter.get_active_providers", return_value=[]):
            res = AIManager.process_issue_analysis(b"image_bytes", "Pothole description", "Road Damage")

        self.assertFalse(res["success"])
        self.assertEqual(res["message"], "AI service temporarily unavailable.")

    def test_openrouter_uses_configured_model_name(self):
        """
        Verify OpenRouter sends the configured model name to the API.
        """
        from apps.ai_core.providers.openrouter import OpenRouterProvider

        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key"}, clear=False):
            provider = OpenRouterProvider(model_name="openrouter/auto")

            response = Mock()
            response.status_code = 200
            response.json.return_value = {
                "choices": [{"message": {"content": "ok"}}]
            }

            with patch("apps.ai_core.providers.openrouter.requests.post", return_value=response) as mock_post:
                result = provider.generate_text("hello world")

        self.assertTrue(result["success"])
        self.assertEqual(result["model"], "openrouter/auto")
        self.assertEqual(mock_post.call_args.kwargs["json"]["model"], "openrouter/auto")

    def test_openrouter_enables_reasoning_and_headers(self):
        """
        Verify OpenRouter request payload includes reasoning and optional leaderboard headers.
        """
        from apps.ai_core.providers.openrouter import OpenRouterProvider

        with patch.dict(os.environ, {
            "OPENROUTER_API_KEY": "test-key",
            "OPENROUTER_REASONING_ENABLED": "true",
            "OPENROUTER_HTTP_REFERER": "http://localhost:8000",
            "OPENROUTER_TITLE": "NagarNetra"
        }, clear=False):
            provider = OpenRouterProvider(model_name="openrouter/free")

            response = Mock()
            response.status_code = 200
            response.json.return_value = {
                "choices": [{"message": {"content": "ok", "reasoning_details": ["step 1"]}}]
            }

            with patch("apps.ai_core.providers.openrouter.requests.post", return_value=response) as mock_post:
                result = provider.generate_text("hello world")

        self.assertTrue(result["success"])
        self.assertEqual(result["reasoning_details"], ["step 1"])
        self.assertEqual(mock_post.call_args.kwargs["json"]["reasoning"], {"enabled": True})
        self.assertEqual(mock_post.call_args.kwargs["headers"]["Referer"], "http://localhost:8000")
        self.assertEqual(mock_post.call_args.kwargs["headers"]["X-Title"], "NagarNetra")

    def test_openrouter_sets_user_agent_header(self):
        """
        Verify OpenRouter sends a User-Agent header for service compatibility.
        """
        from apps.ai_core.providers.openrouter import OpenRouterProvider

        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key"}, clear=False):
            provider = OpenRouterProvider(model_name="openrouter/free")
            response = Mock()
            response.status_code = 200
            response.json.return_value = {"choices": [{"message": {"content": "ok"}}]}

            with patch("apps.ai_core.providers.openrouter.requests.post", return_value=response) as mock_post:
                provider.generate_text("hello world")

        self.assertEqual(mock_post.call_args.kwargs["headers"]["User-Agent"], "NagarNetra/1.0")

    def test_openrouter_normalizes_complex_response_content(self):
        """
        Verify OpenRouter adapter can normalize list-based content responses.
        """
        from apps.ai_core.providers.openrouter import OpenRouterProvider

        provider = OpenRouterProvider(model_name="openrouter/free")
        response = {
            "choices": [{
                "message": {
                    "content": [
                        {"type": "text", "text": "{\"category\": \"Road Damage\"}"},
                        {"type": "text", "text": "\n{\"summary\": \"Pothole hazard\"}"}
                    ],
                    "reasoning_details": None
                }
            }]
        }

        extracted = provider._extract_response_message(response)
        self.assertIsInstance(extracted["text"], str)
        self.assertIn('"category"', extracted["text"])

    def test_manager_fails_when_ai_response_missing_required_keys(self):
        """
        Verify the manager rejects incomplete AI responses and does not create a fallback result.
        """
        from apps.ai_core.manager import AIManager
        from apps.ai_core.health import AIHealthMonitor

        class FakeOpenRouterAdapter:
            def analyze_image(self, image_data, prompt):
                return {
                    "text": '{"category":"Road Damage","summary":"Hole in road","severity":8.0,"priority":"High","department":"Public Works","confidence":95}',
                    "reasoning_details": None,
                }

        with patch("apps.ai_core.manager.AIRouter.get_active_providers", return_value=[type("Prov", (), {"name": "OpenRouter", "model_name": "openrouter/free"})()]), patch.object(AIHealthMonitor, "get_provider_adapter", return_value=FakeOpenRouterAdapter()):
            result = AIManager.process_issue_analysis(b"fake-image-bytes", "Pothole", "Road Damage")

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "AI service temporarily unavailable.")
