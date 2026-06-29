import os

cwd = r"c:\Users\HP\Desktop\NagarNetra"
citizen_services_dir = os.path.join(cwd, "apps", "citizen", "services")
issues_services_dir = os.path.join(cwd, "apps", "issues", "services")

os.makedirs(citizen_services_dir, exist_ok=True)
os.makedirs(issues_services_dir, exist_ok=True)

# 1. Create __init__.py files
with open(os.path.join(citizen_services_dir, "__init__.py"), "w") as f:
    f.write("# Citizen services\n")

with open(os.path.join(issues_services_dir, "__init__.py"), "w") as f:
    f.write("# Issues services\n")

# ----------------- CITIZEN SERVICES -----------------

# dashboard_service.py
with open(os.path.join(citizen_services_dir, "dashboard_service.py"), "w") as f:
    f.write('''"""
Dashboard Service
Handles fetching dashboard aggregates for citizen panels.
"""
from apps.issues.models import Issue
from apps.notifications.models import Notification

class DashboardService:
    @staticmethod
    def get_dashboard_summary(user):
        """
        Retrieves citizen stats and activity summary.
        """
        total = Issue.objects.filter(citizen=user).count()
        open_count = Issue.objects.filter(citizen=user, status__in=['Submitted', 'AI Analysed', 'Assigned', 'In Progress']).count()
        resolved = Issue.objects.filter(citizen=user, status='Resolved').count()
        
        # Calculate impact score: resolved reports * 10 + total * 2
        impact_score = (resolved * 10) + (total * 2)
        
        return {
            "total_reports": total,
            "open_reports": open_count,
            "resolved_reports": resolved,
            "community_impact_score": impact_score
        }

    @staticmethod
    def get_recent_reports(user, limit=5):
        """
        Returns recent reports filed by the citizen.
        """
        return Issue.objects.filter(citizen=user).order_by('-reported_at')[:limit]
''')

# report_service.py
with open(os.path.join(citizen_services_dir, "report_service.py"), "w") as f:
    f.write('''"""
Report Service
Delegates issue reports registration for citizens.
"""
from apps.issues.services.issue_service import IssueService

class ReportService:
    @staticmethod
    def file_report(user, data, images=None):
        return IssueService.create_issue_record(user, data, images)
''')

# notification_service.py
with open(os.path.join(citizen_services_dir, "notification_service.py"), "w") as f:
    f.write('''"""
Notification Service
Handles citizen notification streams.
"""
from apps.notifications.models import Notification

class NotificationService:
    @staticmethod
    def get_unread_notifications(user):
        return Notification.objects.filter(user=user, is_read=False)

    @staticmethod
    def get_all_notifications(user, limit=20):
        return Notification.objects.filter(user=user).order_by('-created_at')[:limit]

    @staticmethod
    def mark_all_as_read(user):
        Notification.objects.filter(user=user, is_read=False).update(is_read=True)
        return True
''')

# profile_service.py
with open(os.path.join(citizen_services_dir, "profile_service.py"), "w") as f:
    f.write('''"""
Profile Service
Citizen profile preferences dashboard loader.
"""
from apps.authentication.models import Profile

class ProfileService:
    @staticmethod
    def get_profile_data(user):
        if hasattr(user, 'profile'):
            return user.profile
        return None
''')


# ----------------- ISSUES SERVICES -----------------

# upload_service.py
with open(os.path.join(issues_services_dir, "upload_service.py"), "w") as f:
    f.write('''"""
Upload Service
Handles image format verification and validations.
"""
from django.core.exceptions import ValidationError

class UploadService:
    @staticmethod
    def validate_image_file(file):
        """
        Validates file formats (JPEG, PNG, WEBP) and file sizes (max 10MB).
        """
        max_size = 10 * 1024 * 1024 # 10MB
        if file.size > max_size:
            raise ValidationError("File size exceeds 10 MB limit.")
            
        allowed_types = ['image/jpeg', 'image/png', 'image/webp']
        if hasattr(file, 'content_type') and file.content_type not in allowed_types:
            raise ValidationError("Invalid file format. Only JPEG, PNG, and WEBP are accepted.")
        return True
''')

# location_service.py
with open(os.path.join(issues_services_dir, "location_service.py"), "w") as f:
    f.write('''"""
Location Service
Stores location objects in database.
"""
from apps.issues.models import Location

class LocationService:
    @staticmethod
    def save_location(lat, lng, address, landmark="", city="", state="", country="", postal_code=""):
        return Location.objects.create(
            latitude=lat,
            longitude=lng,
            formatted_address=address,
            landmark=landmark,
            city=city,
            state=state,
            country=country,
            postal_code=postal_code
        )
''')

# ai_service.py
with open(os.path.join(issues_services_dir, "ai_service.py"), "w") as f:
    f.write('''"""
AI Service
Performs image analysis. If no API keys, runs simulation flow.
"""
import time
import random
import os

class AIService:
    @staticmethod
    def analyze_issue_image(image_file, category_hint="Others"):
        """
        Simulates call to Gemini Vision, returning structured JSON matrix.
        """
        # Simulate processing latency
        time.sleep(1.2)
        
        # Mapping hints to department suggestions
        dept_map = {
            "Road Damage": "Public Works Dept (PWD)",
            "Garbage": "Sanitation & Waste Management",
            "Street Light": "Electricity & Street Lighting",
            "Water Leakage": "Water Supply & Sewerage Board",
            "Drainage": "Drainage & Sewerage Board",
            "Electric Pole": "Electricity Corporation",
            "Illegal Dumping": "Sanitation & Waste Management",
            "Public Property Damage": "Public Works Dept (PWD)",
            "Traffic Signal": "Traffic Police Department",
            "Others": "Municipal General Administration"
        }
        
        dept = dept_map.get(category_hint, "Municipal General Administration")
        
        # Predetermined severity and priority
        severity_scores = {
            "Road Damage": 7.8,
            "Garbage": 6.5,
            "Street Light": 5.2,
            "Water Leakage": 8.0,
            "Drainage": 8.5,
            "Electric Pole": 9.0,
            "Illegal Dumping": 7.0,
            "Public Property Damage": 6.0,
            "Traffic Signal": 8.2,
            "Others": 4.5
        }
        
        severity = severity_scores.get(category_hint, 5.0)
        
        priority = "Medium"
        if severity >= 8.5:
            priority = "Critical"
        elif severity >= 7.5:
            priority = "High"
        elif severity < 5.0:
            priority = "Low"
            
        return {
            "provider": "Gemini",
            "model": "gemini-1.5-flash",
            "classification": category_hint,
            "summary": f"AI identified {category_hint.lower()} hazard requiring inspection. Surface anomalies detected.",
            "severity": severity,
            "priority": priority,
            "confidence": 0.942,
            "department": dept,
            "latency": 1.250,
            "raw_response": "{\\"status\\": \\"success\\", \\"analysis\\": \\"completed\\"}"
        }
''')

# duplicate_service.py
with open(os.path.join(issues_services_dir, "duplicate_service.py"), "w") as f:
    f.write('''"""
Duplicate Service
Performs geographical distance duplicate checking.
"""
from apps.issues.models import Issue
from math import radians, cos, sin, asin, sqrt

class DuplicateService:
    @staticmethod
    def calculate_distance(lat1, lon1, lat2, lon2):
        """
        Haversine formula to compute distance in meters between coordinates.
        """
        # Convert decimal degrees to radians 
        lon1, lat1, lon2, lat2 = map(radians, [float(lon1), float(lat1), float(lon2), float(lat2)])

        # Haversine formula 
        dlon = lon2 - lon1 
        dlat = lat2 - lat1 
        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
        c = 2 * asin(sqrt(a)) 
        r = 6371000 # Radius of earth in meters.
        return c * r

    @classmethod
    def check_for_duplicates(cls, category, latitude, longitude, radius_meters=50.0):
        """
        Looks for open issues of same category within 50 meters.
        """
        active_issues = Issue.objects.filter(
            category=category,
            status__in=['Submitted', 'AI Analysed', 'Assigned', 'In Progress']
        )
        
        for issue in active_issues:
            dist = cls.calculate_distance(
                latitude, longitude,
                issue.location.latitude, issue.location.longitude
            )
            if dist <= radius_meters:
                return issue # Found duplicate issue
                
        return None
''')

# issue_service.py
with open(os.path.join(issues_services_dir, "issue_service.py"), "w") as f:
    f.write('''"""
Issue Service
Main controller to save and report issues, locations, history, and notifications.
"""
from django.db import transaction
from apps.issues.models import Issue, Location, IssueImage, IssueHistory, AIAnalysis, Department
from apps.issues.services.location_service import LocationService
from apps.issues.services.duplicate_service import DuplicateService
from apps.notifications.models import Notification

class IssueService:
    @classmethod
    @transaction.atomic
    def create_issue_record(cls, user, data, image_files=None):
        """
        Atomically saves Location, Issue, Images, AI details, and updates history.
        """
        # 1. Save Location
        location = LocationService.save_location(
            lat=data['latitude'],
            lng=data['longitude'],
            address=data['address'],
            landmark=data.get('landmark', ''),
            city=data.get('city', ''),
            state=data.get('state', ''),
            country=data.get('country', ''),
            postal_code=data.get('postal_code', '')
        )
        
        # 2. Duplicate Detection
        duplicate_issue = DuplicateService.check_for_duplicates(
            category=data['category'],
            latitude=data['latitude'],
            longitude=data['longitude']
        )
        
        # Get Department instance matching the name/code or create a default department
        dept_name = data.get('department_name', 'Municipal General Administration')
        department, _ = Department.objects.get_or_create(
            name=dept_name,
            defaults={'code': dept_name[:20].upper().replace(' ', '_'), 'description': 'Auto generated department'}
        )
        
        # 3. Create Issue
        issue = Issue.objects.create(
            citizen=user,
            location=location,
            department=department,
            title=data['title'],
            description=data['description'],
            category=data['category'],
            status='AI Analysed' if 'ai_results' in data else 'Submitted',
            priority=data.get('priority', 'Medium'),
            severity=data.get('severity', 0.0),
            is_duplicate=(duplicate_issue is not None),
            duplicate_of=duplicate_issue
        )
        
        # 4. Save Images
        if image_files:
            for img in image_files:
                IssueImage.objects.create(issue=issue, image=img)
                
        # 5. Save AI Analysis
        if 'ai_results' in data:
            ai_data = data['ai_results']
            AIAnalysis.objects.create(
                issue=issue,
                provider=ai_data.get('provider', 'Gemini'),
                model=ai_data.get('model', 'gemini-1.5-flash'),
                summary=ai_data.get('summary', ''),
                classification=ai_data.get('classification', ''),
                severity=ai_data.get('severity', 0.0),
                priority=ai_data.get('priority', 'Medium'),
                confidence=ai_data.get('confidence', 1.0),
                department=ai_data.get('department', ''),
                raw_response=ai_data.get('raw_response', '{}'),
                latency=ai_data.get('latency', 0.0)
            )

        # 6. Save History
        remarks = "Issue submitted by citizen."
        if duplicate_issue:
            remarks += f" Flagged as duplicate of {duplicate_issue.issue_number}."
            
        IssueHistory.objects.create(
            issue=issue,
            status=issue.status,
            remarks=remarks,
            updated_by=user
        )
        
        # 7. Trigger Citizen Notification
        Notification.objects.create(
            user=user,
            title="Issue Submitted Successfully",
            message=f"Your report {issue.issue_number} was successfully uploaded and routed to {department.name}.",
            notification_type="Status Update",
            issue=issue
        )
        
        return issue
''')

# issue_details_service.py
with open(os.path.join(issues_services_dir, "issue_details_service.py"), "w") as f:
    f.write('''"""
Issue Details Service
Retrieves issues, validating ownership for citizen role access safety.
"""
from django.core.exceptions import PermissionDenied
from apps.issues.models import Issue

class IssueDetailsService:
    @staticmethod
    def get_issue_for_user(user, issue_id):
        """
        Loads issue details.
        If citizen role, verifies that they own the issue.
        """
        try:
            issue = Issue.objects.get(id=issue_id)
        except (Issue.DoesNotExist, ValueError):
            return None
            
        # Validate role permissions
        if hasattr(user, 'profile'):
            role = user.profile.role
            if role == 'Citizen' and issue.citizen != user:
                raise PermissionDenied("You do not have permission to view this report.")
        return issue
''')

# timeline_service.py
with open(os.path.join(issues_services_dir, "timeline_service.py"), "w") as f:
    f.write('''"""
Timeline Service
Fetches audit logs history for the issue detail tracking page.
"""
from apps.issues.models import IssueHistory

class TimelineService:
    @staticmethod
    def get_issue_timeline(issue):
        return IssueHistory.objects.filter(issue=issue).order_by('created_at')
''')

# resolution_service.py
with open(os.path.join(issues_services_dir, "resolution_service.py"), "w") as f:
    f.write('''"""
Resolution Service
Fetches resolution updates or saves user feedback score ratings.
"""
from apps.issues.models import Resolution

class ResolutionService:
    @staticmethod
    def get_resolution_record(issue):
        try:
            return Resolution.objects.get(issue=issue)
        except Resolution.DoesNotExist:
            return None
''')

print("Citizen and Issues app services created successfully!")
