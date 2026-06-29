import uuid
import datetime
from django.db import models
from django.contrib.auth.models import User

class Department(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'department'

    def __str__(self):
        return f"{self.name} ({self.code})"

class Location(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    formatted_address = models.TextField()
    landmark = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    state = models.CharField(max_length=100, blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)
    postal_code = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'location'

    def __str__(self):
        return self.formatted_address

class Issue(models.Model):
    CATEGORY_CHOICES = (
        ('Road Damage', 'Road Damage'),
        ('Garbage', 'Garbage'),
        ('Street Light', 'Street Light'),
        ('Water Leakage', 'Water Leakage'),
        ('Drainage', 'Drainage'),
        ('Electric Pole', 'Electric Pole'),
        ('Illegal Dumping', 'Illegal Dumping'),
        ('Traffic Signal', 'Traffic Signal'),
        ('Public Property Damage', 'Public Property Damage'),
        ('Others', 'Others'),
    )

    STATUS_CHOICES = (
        ('Submitted', 'Submitted'),
        ('AI Analysed', 'AI Analysed'),
        ('Assigned', 'Assigned'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
        ('Rejected', 'Rejected'),
        ('Closed', 'Closed'),
    )

    PRIORITY_CHOICES = (
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
        ('Critical', 'Critical'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    issue_number = models.CharField(max_length=50, unique=True, blank=True)
    citizen = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reported_issues')
    location = models.ForeignKey(Location, on_delete=models.CASCADE, related_name='issues')
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True, related_name='issues')
    title = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Submitted')
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='Medium')
    severity = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
    visibility = models.CharField(max_length=20, default='Public')
    is_duplicate = models.BooleanField(default=False)
    duplicate_of = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='duplicates')
    assigned_officer = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_issues')
    reported_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'issue'
        ordering = ['-reported_at']

    def __str__(self):
        return f"{self.issue_number} - {self.title}"

    def save(self, *args, **kwargs):
        if not self.issue_number:
            year = datetime.datetime.now().year
            # Count existing issues in this year to build format NN-2026-000001
            count = Issue.objects.filter(created_at__year=year).count() + 1
            self.issue_number = f"NN-{year}-{count:06d}"
        super().save(*args, **kwargs)

class IssueImage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='issues/')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'issue_image'

class IssueHistory(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='history')
    status = models.CharField(max_length=50)
    remarks = models.TextField()
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'issue_history'
        ordering = ['created_at']

class AIAnalysis(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    issue = models.OneToOneField(Issue, on_delete=models.CASCADE, related_name='ai_analysis')
    provider = models.CharField(max_length=50) # e.g. Gemini, OpenAI

    model = models.CharField(max_length=100) # e.g. gemini-1.5-flash
    summary = models.TextField()
    classification = models.CharField(max_length=100)
    severity = models.DecimalField(max_digits=3, decimal_places=1)
    priority = models.CharField(max_length=20)
    confidence = models.DecimalField(max_digits=4, decimal_places=3)
    department = models.CharField(max_length=100)
    raw_response = models.TextField()
    latency = models.DecimalField(max_digits=6, decimal_places=3)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'ai_analysis'

class Resolution(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    issue = models.OneToOneField(Issue, on_delete=models.CASCADE, related_name='resolution')
    resolution_notes = models.TextField()
    completion_time = models.DateTimeField(null=True, blank=True)
    resolved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='resolutions_made')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'resolution'

class Comment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='issue_comments')
    comment_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'comment'
        ordering = ['created_at']
