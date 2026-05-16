# apps/medical_schedule/views_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import MedicalSchedule
from .serializers import MedicalScheduleSerializer

class ScheduleListCreateAPIView(APIView):
    # 強制必須攜帶 JWT Token 登入才能造訪
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        權限分流：普通醫護只能看自己的班，ADMIN 可以看全院的班
        """
        user = request.user
        
        if user.role == 'ADMIN' or user.department == 'ADMIN':
            # 主管看全部
            schedules = MedicalSchedule.objects.all()
        else:
            # 普通人只能過濾出跟自己有關的班表
            schedules = MedicalSchedule.objects.filter(staff=user)

        serializer = MedicalScheduleSerializer(schedules, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        """
        建立新排班：只有行政主管(ADMIN)准許排班
        """
        user = request.user
        
        # 🛑 權限防線：如果不是行政主管，直接無情拒絕
        if user.role != 'ADMIN' and user.department != 'ADMIN':
            return Response(
                {"detail": "權限不足！只有行政主管或排班人員可以建立班表。"},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = MedicalScheduleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)