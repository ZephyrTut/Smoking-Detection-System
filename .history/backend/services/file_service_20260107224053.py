"""
File upload service for handling file uploads and storage.
"""
import os
import uuid
import hashlib
from datetime import datetime
from pathlib import Path

from django.conf import settings
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile


class FileUploadService:
    """Service for handling file uploads."""
    
    UPLOAD_DIR = 'uploads'
    RESULT_DIR = 'results'
    
    @classmethod
    def generate_unique_filename(cls, original_filename: str) -> str:
        """Generate a unique filename while preserving extension."""
        ext = os.path.splitext(original_filename)[1].lower()
        unique_id = uuid.uuid4().hex[:12]
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        return f"{timestamp}_{unique_id}{ext}"
    
    @classmethod
    def get_upload_path(cls, filename: str, subfolder: str = None) -> str:
        """Get the full upload path for a file."""
        date_path = datetime.now().strftime('%Y/%m/%d')
        if subfolder:
            return os.path.join(cls.UPLOAD_DIR, subfolder, date_path, filename)
        return os.path.join(cls.UPLOAD_DIR, date_path, filename)
    
    @classmethod
    def get_result_path(cls, filename: str) -> str:
        """Get the full result path for a file."""
        date_path = datetime.now().strftime('%Y/%m/%d')
        return os.path.join(cls.RESULT_DIR, date_path, filename)
    
    @classmethod
    def save_uploaded_file(cls, file, subfolder: str = None) -> dict:
        """
        Save an uploaded file and return file info.
        
        Args:
            file: The uploaded file object
            subfolder: Optional subfolder within uploads directory
            
        Returns:
            dict: File information including path, name, size, etc.
        """
        original_name = file.name
        unique_name = cls.generate_unique_filename(original_name)
        upload_path = cls.get_upload_path(unique_name, subfolder)
        
        # Ensure directory exists
        full_path = os.path.join(settings.MEDIA_ROOT, upload_path)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        
        # Calculate file hash for deduplication check
        file_hash = cls.calculate_file_hash(file)
        
        # Save file
        saved_path = default_storage.save(upload_path, ContentFile(file.read()))
        
        # Get absolute path
        absolute_path = os.path.join(settings.MEDIA_ROOT, saved_path)
        
        return {
            'path': saved_path,
            'absolute_path': absolute_path,
            'original_name': original_name,
            'saved_name': unique_name,
            'size': file.size,
            'hash': file_hash,
            'url': f"{settings.MEDIA_URL}{saved_path}",
        }
    
    @classmethod
    def calculate_file_hash(cls, file, algorithm: str = 'md5') -> str:
        """Calculate hash of file content."""
        hash_obj = hashlib.new(algorithm)
        
        # Reset file pointer
        file.seek(0)
        
        # Read in chunks for large files
        for chunk in file.chunks():
            hash_obj.update(chunk)
        
        # Reset file pointer for further use
        file.seek(0)
        
        return hash_obj.hexdigest()
    
    @classmethod
    def delete_file(cls, file_path: str) -> bool:
        """Delete a file from storage."""
        try:
            if default_storage.exists(file_path):
                default_storage.delete(file_path)
                return True
        except Exception:
            pass
        return False
    
    @classmethod
    def get_file_extension(cls, filename: str) -> str:
        """Get file extension in lowercase."""
        return os.path.splitext(filename)[1].lower()
    
    @classmethod
    def is_image(cls, filename: str) -> bool:
        """Check if file is an image based on extension."""
        image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp']
        return cls.get_file_extension(filename) in image_extensions
    
    @classmethod
    def is_video(cls, filename: str) -> bool:
        """Check if file is a video based on extension."""
        video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm']
        return cls.get_file_extension(filename) in video_extensions
    
    @classmethod
    def get_file_type(cls, filename: str) -> str:
        """Get file type (image/video/unknown)."""
        if cls.is_image(filename):
            return 'image'
        elif cls.is_video(filename):
            return 'video'
        return 'unknown'
