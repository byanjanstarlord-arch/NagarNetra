import json
from apps.ai_core.manager import AIManager

class AIService:
    @staticmethod
    def analyze_issue_image(image_file, category_hint="Others"):
        """
        Coordinates issue image analysis using the central AIManager orchestration core.
        """
        # Ensure file pointer is reset
        image_file.seek(0)
        image_bytes = image_file.read()
        image_file.seek(0) # reset for subsequent writes

        # Call the orchestrator AI Manager (NEVER bypass!)
        res = AIManager.process_issue_analysis(
            image_data=image_bytes,
            description=f"Citizen reported category hint: {category_hint}",
            category_hint=category_hint
        )

        if res["success"]:
            data = res["data"]
            
            # Map PWD and sanitation naming conventions if returned by AI
            dept = data.get("department", "Municipal General Administration")
            if dept == "Sanitation":
                dept = "Sanitation & Waste Management"
            elif dept == "Roads" or dept == "Public Works":
                dept = "Public Works Dept (PWD)"
            elif dept == "Electricity":
                dept = "Electricity & Street Lighting"
            elif dept == "Water Supply":
                dept = "Water Supply & Sewerage Board"
            elif dept == "Drainage":
                dept = "Drainage & Sewerage Board"

            return {
                "provider": res["provider"],
                "model": res["model"],
                "classification": data.get("category", category_hint),
                "summary": data.get("summary", ""),
                "severity": float(data.get("severity", 5.0)),
                "priority": data.get("priority", "Medium"),
                "confidence": float(data.get("confidence", 85.0)) / 100.0 if float(data.get("confidence", 85.0)) > 1.0 else float(data.get("confidence", 0.85)),
                "department": dept,
                "latency": res.get("latency", 0.0),
                "raw_response": json.dumps(data)
            }
        else:
            raise ValueError(res.get("message", "AI service temporarily unavailable. Please try again later."))
