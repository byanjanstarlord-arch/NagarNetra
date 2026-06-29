import uuid
from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
    """
    Profile model extending the standard Django User model.
    Stores additional citizen and authority attributes.
    """
    ROLE_CHOICES = (
        ('Citizen', 'Citizen'),
        ('Authority', 'Authority'),
        ('Admin', 'Admin'),
    )
    THEME_CHOICES = (
        ('light', 'light'),
        ('dark', 'dark'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='Citizen')
    theme = models.CharField(max_length=10, choices=THEME_CHOICES, default='light')
    city = models.CharField(max_length=100, blank=True, null=True)
    state = models.CharField(max_length=100, blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)
    language = models.CharField(max_length=10, default='en')
    department = models.ForeignKey('issues.Department', on_delete=models.SET_NULL, null=True, blank=True, related_name='officer_profiles')
    last_activity = models.DateTimeField(auto_now=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'profile'
        indexes = [
            models.Index(fields=['role'], name='idx_profile_role'),
            models.Index(fields=['city'], name='idx_profile_city'),
            models.Index(fields=['theme'], name='idx_profile_theme'),
        ]

    def __str__(self):
        return f"{self.user.username}'s profile ({self.role})"

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """
    Signal handler to automatically create Profile when User is created.
    """
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """
    Signal handler to save Profile when User is updated.
    """
    if hasattr(instance, 'profile'):
        instance.profile.save()
