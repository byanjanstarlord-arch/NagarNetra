from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
import json

from apps.issues.models import Issue, Location, IssueImage, Department
from apps.issues.services.issue_service import IssueService
from apps.issues.services.issue_details_service import IssueDetailsService
from apps.issues.services.timeline_service import TimelineService
from apps.issues.services.resolution_service import ResolutionService
from apps.issues.services.ai_service import AIService
from apps.issues.services.upload_service import UploadService

@login_required
def report_issue_view(request):
    """
    Renders the Report Issue form page.
    """
    return render(request, "issues/report_issue.html")

@login_required
def submit_issue_view(request):
    """
    Handles form submission for reporting a civic issue.
    """
    if request.method == "POST":
        try:
            # 1. Validate simple inputs
            title = request.POST.get('title')
            category = request.POST.get('category')
            description = request.POST.get('description')
            lat = request.POST.get('latitude')
            lng = request.POST.get('longitude')
            address = request.POST.get('address')
            landmark = request.POST.get('landmark', '')

            if not all([title, category, description, lat, lng, address]):
                raise ValueError("Missing required fields. Please fill in all location and issue fields.")

            # Parse files
            files = request.FILES.getlist('images')
            if not files:
                raise ValueError("At least one image attachment is required to report an issue.")

            # Validate files format and size
            for f in files:
                UploadService.validate_image_file(f)

            # Build data packet
            data = {
                "title": title,
                "category": category,
                "description": description,
                "latitude": float(lat),
                "longitude": float(lng),
                "address": address,
                "landmark": landmark,
            }

            # If AI analysis was run and cached in form hidden fields, extract it.
            # Otherwise, force a backend AI analysis and do not generate default values.
            ai_data_json = request.POST.get('ai_analysis_data')
            ai_data = None
            required_ai_keys = [
                'provider', 'model', 'classification', 'summary', 'severity',
                'priority', 'confidence', 'department', 'latency', 'raw_response'
            ]

            if ai_data_json:
                try:
                    ai_data = json.loads(ai_data_json)
                except json.JSONDecodeError:
                    ai_data = None

            if ai_data is None or not all(key in ai_data for key in required_ai_keys):
                # Force backend AI analysis if client-side cached AI data is absent or incomplete.
                ai_data = AIService.analyze_issue_image(files[0], category)

            data['ai_results'] = ai_data
            data['priority'] = ai_data['priority']
            data['severity'] = ai_data['severity']
            data['department_name'] = ai_data['department']

            # Create the issue
            issue = IssueService.create_issue_record(request.user, data, files)
            messages.success(request, f"Issue {issue.issue_number} has been reported successfully.")
            return redirect("issues:report_success", issue_id=issue.id)

        except Exception as e:
            messages.error(request, f"Failed to submit issue: {str(e)}")
            return redirect("issues:report_issue")
            
    return redirect("issues:report_issue")

@login_required
def report_success_view(request, issue_id):
    """
    Renders success page detailing issue number and routing.
    """
    issue = get_object_or_404(Issue, id=issue_id, citizen=request.user)
    return render(request, "issues/report_success.html", {"issue": issue})

@login_required
def issue_details_view(request, issue_id):
    """
    Renders detailed issue details screen including location map and timeline history.
    """
    issue = IssueDetailsService.get_issue_for_user(request.user, issue_id)
    if not issue:
        return render(request, "base/404.html", status=404)
        
    timeline = TimelineService.get_issue_timeline(issue)
    resolution = ResolutionService.get_resolution_record(issue)
    
    # Retrieve active comments
    comments = issue.comments.all()

    context = {
        "issue": issue,
        "timeline": timeline,
        "resolution": resolution,
        "comments": comments
    }
    return render(request, "issues/issue_details.html", context)

@csrf_exempt
@login_required
def analyze_api(request):
    """
    API endpoint for interactive AI photo scan preview before report submission.
    """
    if request.method == "POST":
        try:
            image_file = request.FILES.get('image')
            if not image_file:
                image_files = request.FILES.getlist('images')
                image_file = image_files[0] if image_files else None

            if not image_file:
                return JsonResponse({"success": False, "error": "No image attachment was uploaded."}, status=400)
            
            category = request.POST.get('category', 'Others')
            
            # Validate size & formats
            UploadService.validate_image_file(image_file)
            
            # Execute Gemini parsing simulation
            ai_data = AIService.analyze_issue_image(image_file, category)
            
            return JsonResponse({"success": True, "analysis": ai_data})
        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)}, status=400)
            
    return JsonResponse({"success": False, "error": "Invalid request method"}, status=405)

@login_required
def issue_timeline_view(request, issue_id):
    """
    Renders timeline-only details view.
    """
    issue = IssueDetailsService.get_issue_for_user(request.user, issue_id)
    if not issue:
        return render(request, "base/404.html", status=404)
    timeline = TimelineService.get_issue_timeline(issue)
    return render(request, "issues/issue_timeline.html", {"issue": issue, "timeline": timeline})

@login_required
def add_comment_view(request, issue_id):
    """
    Citizen actions: adds comment to issue reports.
    """
    if request.method == "POST":
        issue = IssueDetailsService.get_issue_for_user(request.user, issue_id)
        if not issue:
            return render(request, "base/404.html", status=404)
            
        comment_text = request.POST.get('comment')
        if comment_text:
            from apps.issues.models import Comment
            Comment.objects.create(
                issue=issue,
                user=request.user,
                comment_text=comment_text
            )
            messages.success(request, "Comment posted successfully.")
            
    return redirect("issues:issue_details", issue_id=issue_id)
