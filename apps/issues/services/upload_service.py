"""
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
