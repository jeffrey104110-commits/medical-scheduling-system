# apps/medical_sop/urls.py
from django.urls import path
from .views_api import SOPListCreateAPIView

urlpatterns = [
    path('sops/', SOPListCreateAPIView.as_view(), name='sop-list-create'),
]
