# apps/medical_auth/serializers.py
from rest_framework import serializers
from .models import CustomUser

class RegisterSerializer(serializers.ModelSerializer):
    # 確保密碼在傳輸和顯示時，不會出現在 API 的回傳結果中 (只寫不讀)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ['username', 'password', 'email', 'role', 'department', 'employee_id']

    def validate_employee_id(self, value):
        """
        自定義業務邏輯檢查：
        模擬真實醫院流程，如果註冊職位是『醫師』或『護理師』，就強制必須填寫員工編號。
        """
        role = self.initial_data.get('role')
        if role in [CustomUser.Role.DOCTOR, CustomUser.Role.NURSE] and not value:
            raise serializers.ValidationError("醫護人員（醫師/護理師）必須填寫員工編號！")
        return value

    def create(self, validated_data):
        # 關鍵：必須使用 create_user 才能幫密碼做安全雜湊加密（Hash），不能直接存明碼！
        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data.get('email', ''),
            role=validated_data.get('role', CustomUser.Role.ADMIN),
            department=validated_data.get('department', CustomUser.Department.ADMIN),
            employee_id=validated_data.get('employee_id', None)
        )
        return user

# apps/medical_auth/serializers.py (追加在檔案最下方)
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class MedicalTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        # 繼承原本的 Token 生成邏輯
        token = super().get_token(user)

        # 🟢 關鍵亮點：把我們自定義的醫療欄位「塞進通行證」裡！
        token['role'] = user.role
        token['department'] = user.department
        token['employee_id'] = user.employee_id

        return token



