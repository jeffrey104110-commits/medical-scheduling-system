# apps/medical_sop/views_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated  # 🟢 強制必須登入才能使用
from .models import MedicalSOP
from .serializers import MedicalSOPSerializer

class SOPListCreateAPIView(APIView):
    # 🛡️ 宣告安全防線：前端必須在 Header 帶上 JWT 通行證，否則直接被擋在門外 (401 Unauthorized)
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        核心亮點：根據登入醫護人員的 Token Payload 進行「跨科別數據隔離」
        """
        user = request.user
        
        # 🟢 如果是系統管理員/行政主管，放行查看所有人
        if user.role == 'ADMIN' or user.department == 'ADMIN':
            sops = MedicalSOP.objects.all()
        else:
            # 🟢 關鍵防線：如果是普通醫護人員，只撈出符合他所屬部門的 SOP
            sops = MedicalSOP.objects.filter(department=user.department)

        serializer = MedicalSOPSerializer(sops, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        """
        發布一條新 SOP
        """
        serializer = MedicalSOPSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

