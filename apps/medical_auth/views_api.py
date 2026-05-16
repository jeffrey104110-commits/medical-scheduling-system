# apps/medical_auth/views_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from .serializers import RegisterSerializer

class MedicalRegisterAPIView(APIView):
    # 註冊介面必須開放給所有人訪問
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({
                "message": "醫護帳號建立成功！",
                "user": {
                    "username": user.username,
                    "role": user.role,
                    "department": user.department,
                    "employee_id": user.employee_id
                }
            }, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# apps/medical_auth/views_api.py (追加在檔案最下方)
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import MedicalTokenObtainPairSerializer

class MedicalLoginAPIView(TokenObtainPairView):
    # 替換成我們剛剛寫的客製化加密序列化器
    serializer_class = MedicalTokenObtainPairSerializer
