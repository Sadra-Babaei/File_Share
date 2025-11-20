from  django.urls import path

from .views import (
    File_Uploads_views,
    File_Liist_views,
    File_Download_views,
    File_Deleted_views,
)
urlpatterns = [
    path('uploads',File_Uploads_views.as_view(),name='upload'),
    path('list',File_Liist_views.as_view(),name='list'),
    path('download',File_Download_views.as_view(),name='download'),
    path('delete',File_Deleted_views.as_view(),name='delete'),
]