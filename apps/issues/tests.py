from django.test import TestCase
from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse
import json

from apps.issues.models import Issue, Location, Department, AIAnalysis, IssueImage

class IssuesTestCase(TestCase):
    def setUp(self):
        # Create standard test citizen user
        self.user = User.objects.create_user(
            username="citizen.test@nagarnetra.gov",
            email="citizen.test@nagarnetra.gov",
            password="Password123!",
            first_name="Ramesh",
            last_name="Kumar"
        )
        self.profile = self.user.profile
        self.profile.role = "Citizen"
        self.profile.save()
        self.client.force_login(self.user)

        # Create dummy department
        self.dept = Department.objects.create(
            name="Public Works Dept (PWD)",
            code="PWD",
            description="Municipal roads maintenance department"
        )

        # Create a mock location
        self.loc = Location.objects.create(
            latitude=20.2985,
            longitude=85.8320,
            formatted_address="Unit-9 Market Area, Saheed Nagar, Bhubaneswar"
        )

        # Create a mock issue
        self.issue = Issue.objects.create(
            citizen=self.user,
            location=self.loc,
            department=self.dept,
            title="Large pothole blocking left lane",
            description="Detailed pothole description near market square.",
            category="Road Damage",
            status="Submitted",
            priority="High",
            severity=7.8
        )

    def test_report_form_loads(self):
        """
        Verify report issue view loads.
        """
        url = reverse("issues:report_issue")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "issues/report_issue.html")

    def test_submit_report_saves_records(self):
        """
        Tests posting a complete report files creates Location, Issue, Images, AI analysis and timeline events.
        """
        # Create dummy image content
        image_content = b'\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x01\x00`\x00`\x00\x00\xff\xd9'
        image = SimpleUploadedFile("test_pothole.jpg", image_content, content_type="image/jpeg")

        url = reverse("issues:submit_issue")
        
        # Simulated AI analysis results
        ai_data = {
            "provider": "Gemini",
            "model": "gemini-1.5-flash",
            "classification": "Road Damage",
            "summary": "AI identified road damage hazard requiring inspection.",
            "severity": 8.0,
            "priority": "High",
            "confidence": 0.95,
            "department": "Public Works Dept (PWD)",
            "latency": 1.10,
            "raw_response": "{\"category\": \"Road Damage\", \"summary\": \"AI identified road damage hazard requiring inspection.\"}"
        }

        form_data = {
            "title": "Severe pothole near college gate",
            "category": "Road Damage",
            "description": "Very deep pothole on college main street.",
            "latitude": "20.294000",
            "longitude": "85.821000",
            "address": "Maharishi College Road, Saheed Nagar, Bhubaneswar",
            "landmark": "Opposite main gate",
            "images": [image],
            "ai_analysis_data": json.dumps(ai_data)
        }

        response = self.client.post(url, data=form_data)
        
        # Verify redirect to success view
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Issue.objects.filter(title="Severe pothole near college gate").exists())
        
        # Verify signals and details
        new_issue = Issue.objects.get(title="Severe pothole near college gate")
        self.assertEqual(float(new_issue.location.latitude), 20.294)
        self.assertEqual(new_issue.ai_analysis.priority, "High")

        self.assertTrue(new_issue.images.exists())
        self.assertTrue(new_issue.history.exists())

    def test_issue_details_view_loads(self):
        """
        Verify issue details loads successfully.
        """
        url = reverse("issues:issue_details", kwargs={"issue_id": self.issue.id})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "issues/issue_details.html")

    def test_add_comment_view(self):
        """
        Verify comment addition saves and redirects.
        """
        url = reverse("issues:add_comment", kwargs={"issue_id": self.issue.id})
        response = self.client.post(url, data={"comment": "Please resolve this pothole soon!"})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.issue.comments.count(), 1)
        self.assertEqual(self.issue.comments.first().comment_text, "Please resolve this pothole soon!")
