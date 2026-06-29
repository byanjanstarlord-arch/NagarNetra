import os
from django.conf import settings

class PromptManager:
    @staticmethod
    def get_prompt(name: str) -> str:
        """
        Loads prompt template text from the prompts/ directory.
        """
        # Build path to prompts folder inside ai_core
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_dir, 'prompts', f'{name}.txt')
        
        if not os.path.exists(file_path):
            # Fallback inline default prompts if files are somehow missing
            defaults = {
                "issue_analysis": "Analyze the uploaded civic issue. Category Hint: {category_hint}. Description: {description}.",
                "duplicate_detection": "Compare the current issue with existing issues. Category: {category}. Description: {description}.",
                "priority_detection": "Determine the priority. Category: {category}. Description: {description}.",
                "severity_detection": "Determine severity. Category: {category}.",
                "department_recommendation": "Recommend department. Category: {category}.",
                "image_validation": "Validate if the uploaded image represents a real civic issue."
            }
            return defaults.get(name, "")
            
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
