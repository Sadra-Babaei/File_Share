from django.http import FileResponse, Http404
from rest_framework import generics, permissions, status
from rest_framework.generics import get_object_or_404
from rest_framework.response import Response


from uploads.models import UploadedFile
from .serializers import UploadedFileSerializer

# Create your views here.

class File_Uploads_views(generics.CreateAPIView):
    queryset = UploadedFile.objects.all()
    serializer_class = UploadedFileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class File_Liist_views(generics.ListAPIView):

    serializer_class = UploadedFileSerializer
    def get_queryset(self):
        return UploadedFile.objects.filter(owner=self.request.user).order_by('-created_at')


class File_Download_views(generics.GenericAPIView):

    permissions_class =[permissions.AllowAny]
    serializer_class = UploadedFileSerializer

    def get(self,request,token,*args,**kwargs):
        file_object =get_object_or_404(UploadedFile,token=token)

        if file_object.is_expierd():
            raise Http404("Link expired")

        if file_object.is_public or file_object.owner != request.user:

            return Response({'ddetail':'Forbidden'}, status=status.HTTP_403_FORBIDDEN)

        try:
            return FileResponse(file_object.file.open('rb'), as_attachment=True ,filename=file_object.file.name)
        except Exception:
            raise Http404("File not found on server")

class File_Deleted_views(generics.DestroyAPIView):

    queryset = UploadedFile.objects.all()
    pagination_class = [permissions.IsAuthenticated]

    def delete(self, request, pk=None, *args, **kwargs):
        obj =get_object_or_404(UploadedFile ,pk=pk ,owner = request.user)
        obj.file.delete(save=False)
        obj.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)
