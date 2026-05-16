# apps/medical_auth/urls.py
from django.urls import path
from .views_api import MedicalRegisterAPIView, MedicalLoginAPIView  
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('register/', MedicalRegisterAPIView.as_view(), name='medical-register'),

    # 🟢 新增：醫護人員登入取得通行證 (Token) 的接口
    path('login/', MedicalLoginAPIView.as_view(), name='medical-login'),
    
    # 🟢 新增：當通行證過期時，用來拿舊的換新的接口 (業界標配雙 Token 機制)
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
]
