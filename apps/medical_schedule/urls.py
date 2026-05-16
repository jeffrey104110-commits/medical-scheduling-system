# apps/medical_schedule/urls.py
from django.urls import path
from .views_api import ScheduleListCreateAPIView

urlpatterns = [
    path('schedules/', ScheduleListCreateAPIView.as_view(), name='schedule-list-create'),
]

