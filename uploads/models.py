import secrets
import uuid
from datetime import timedelta
from django.contrib.auth import get_user_model
from django.db import models
from django.utils import timezone

User = get_user_model()

def default_expire_time():
    return timezone.now() +timedelta(days= 3)

class UploadedFile(models.Model):
    id = models.UUIDField(primary_key=True ,default=uuid.uuid4 ,editable=False)
    owner =models.ForeignKey(User ,on_delete=models.CASCADE ,null=True ,blank=True,related_name='uploaded_file')
    file =models.FileField(upload_to='user_files/')
    is_public =models.BooleanField(default=True)
    created_at =models.DateTimeField(auto_now_add=True)
    expired_at =models.DateTimeField(default=default_expire_time)
    password =models.CharField(max_length=64 ,null=True ,blank=True)
    token =models.CharField(max_length=64 ,unique=True ,null=True ,blank=True)

    def save(self ,*args ,**kwargs):
        if not self.token:
            self.token =secrets.token_urlsafe(16)
        super().save(*args,**kwargs)

    def is_expired(self):
        return timezone.now() > self.expired_at


    def __str__(self):
        return f"{self.file.name} ({self.id})"
