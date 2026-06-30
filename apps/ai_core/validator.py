import json
import re
from typing import Dict, Any, Optional

class AIValidator:
    @staticmethod
    def clean_json_string(raw_text: str) -> str:
        """
        Cleans markdown JSON block formatting if present.
        """
        cleaned = raw_text.strip()
        # Remove ```json and ``` wraps
        cleaned = re.sub(r'^```json\s*', '', cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r'^```\s*', '', cleaned)
        cleaned = re.sub(r'\s*```$', '', cleaned)
        return cleaned.strip()

    @staticmethod
    def extract_json_strings(raw_text: str) -> list[Dict[str, Any]]:
        """
        Extracts all JSON objects from raw text.
        """
        cleaned = raw_text.strip()
        if not cleaned:
            return []

        results = []
        stack = []
        start_index = None
        for idx, char in enumerate(cleaned):
            if char == '{':
                if not stack:
                    start_index = idx
                stack.append(char)
            elif char == '}' and stack:
                stack.pop()
                if not stack and start_index is not None:
                    candidate = cleaned[start_index:idx + 1]
                    try:
                        parsed = json.loads(candidate)
                        if isinstance(parsed, dict):
                            results.append(parsed)
                    except json.JSONDecodeError:
                        pass
                    start_index = None

        return results

    @staticmethod
    def parse_and_validate(raw_text: str, task_type: str) -> Optional[Dict[str, Any]]:
        """
        Tries to parse raw response text to JSON and checks required keys.
        Returns parsed dict on success, None on validation failure.
        """
        try:
            if isinstance(raw_text, dict):
                data = raw_text
            elif isinstance(raw_text, list):
                raw_text = ' '.join(
                    str(item.get('text', item.get('content', item))) if isinstance(item, dict) else str(item)
                    for item in raw_text
                )
                cleaned_text = AIValidator.clean_json_string(raw_text)
                data = json.loads(cleaned_text)
            else:
                cleaned_text = AIValidator.clean_json_string(str(raw_text))
                try:
                    data = json.loads(cleaned_text)
                except json.JSONDecodeError:
                    extracted_objects = AIValidator.extract_json_strings(cleaned_text)
                    if extracted_objects:
                        merged = {}
                        for obj in extracted_objects:
                            merged.update(obj)
                        data = merged
                    else:
                        # Fallback to a single substring extraction
                        single_candidate = AIValidator.extract_json_string(cleaned_text)
                        data = json.loads(single_candidate)

            if not isinstance(data, dict):
                return None

            # Task-specific validations
            if task_type == 'issue_analysis':
                required_keys = ['category', 'summary', 'severity', 'priority', 'department', 'confidence', 'recommended_action']
                if not all(k in data for k in required_keys):
                    return None
                # Normalize confidence to int
                try:
                    data['confidence'] = int(float(data['confidence']))
                except (ValueError, TypeError):
                    return None
                # Normalize severity to float
                try:
                    data['severity'] = float(data['severity'])
                except (ValueError, TypeError):
                    data['severity'] = 0.0

            elif task_type == 'duplicate_detection':
                required_keys = ['duplicate', 'duplicate_issue', 'confidence']
                if not all(k in data for k in required_keys):
                    return None

            elif task_type == 'image_validation':
                required_keys = ['valid', 'reason']
                if not all(k in data for k in required_keys):
                    return None
                    
            return data
            
        except Exception:
            return None
