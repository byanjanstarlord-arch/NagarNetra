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
    def parse_and_validate(raw_text: str, task_type: str) -> Optional[Dict[str, Any]]:
        """
        Tries to parse raw response text to JSON and checks required keys.
        Returns parsed dict on success, None on validation failure.
        """
        try:
            cleaned_text = AIValidator.clean_json_string(raw_text)
            data = json.loads(cleaned_text)
            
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
                    data['confidence'] = 0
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
