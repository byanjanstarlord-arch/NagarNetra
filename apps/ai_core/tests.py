from django.test import TestCase
from django.conf import settings
from apps.ai_core.prompts import PromptManager
from apps.ai_core.validator import AIValidator
from apps.ai_core.cache import AICache
from apps.ai_core.router import AIRouter
from apps.ai_core.manager import AIManager
from apps.ai_core.models import AIProvider
import json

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

    def test_manager_mock_fallback_logic(self):
        """
        Verify manager triggers mock fallback when API keys are missing and fallback is enabled.
        """
        # Force fallback true
        settings.AI_MOCK_FALLBACK = True
        
        # Call process
        res = AIManager.process_issue_analysis(b"image_bytes", "Pothole description", "Road Damage")
        self.assertTrue(res["success"])
        self.assertEqual(res["provider"], "MockEngine")
        self.assertEqual(res["data"]["category"], "Road Damage")
