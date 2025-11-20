from rest_framework import serializers
from .models import UploadedFile

class UploadedFileSerializer(serializers.ModelSerializer):
    download_url = serializers.SerializerMethodField()

    class Meta:
        model = UploadedFile
        fields = ['id', 'unique_id', 'file', 'is_public', 'expires_at', 'download_url']
        read_only_fields = ['id', 'unique_id', 'expires_at']


    def get_download_url(self, obj):
        return f"/api/download/{obj.token}/"