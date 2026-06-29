"""
Issue Service
Main controller to save and report issues, locations, history, and notifications.
"""
import sys
from io import BytesIO
from PIL import Image
from django.core.files.uploadedfile import InMemoryUploadedFile
from django.db import transaction
from apps.issues.models import Issue, Location, IssueImage, IssueHistory, AIAnalysis, Department
from apps.issues.services.location_service import LocationService
from apps.issues.services.duplicate_service import DuplicateService
from apps.notifications.models import Notification


class IssueService:
    @classmethod
    def compress_image(cls, uploaded_file):
        """
        Compresses an uploaded image file before saving it to models.
        """
        if not uploaded_file:
            return uploaded_file
            
        try:
            img = Image.open(uploaded_file)
            if img.mode != 'RGB':
                img = img.convert('RGB')
                
            output = BytesIO()
            img.save(output, format='JPEG', quality=75, optimize=True)
            output.seek(0)
            
            new_name = uploaded_file.name.rsplit('.', 1)[0] + '.jpg'
            return InMemoryUploadedFile(
                output,
                'ImageField',
                new_name,
                'image/jpeg',
                sys.getsizeof(output),
                None
            )
        except Exception:
            return uploaded_file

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
                compressed_img = cls.compress_image(img)
                IssueImage.objects.create(issue=issue, image=compressed_img)

                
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
