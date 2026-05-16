# apps/medical_schedule/serializers.py
from rest_framework import serializers
from .models import MedicalSchedule

class MedicalScheduleSerializer(serializers.ModelSerializer):
    staff_name = serializers.ReadOnlyField(source='staff.username')

    class Meta:
        model = MedicalSchedule
        fields = ['id', 'staff', 'staff_name', 'start_time', 'end_time', 'notes']

    def validate(self, data):
        """
        全域驗證：核心亮點演算法，精準攔截時間重疊的排班
        """
        start_time = data['start_time']
        end_time = data['end_time']
        staff = data['staff']

        # 🛑 防禦防線 1：結束時間絕對不能早於或等於開始時間
        if end_time <= start_time:
            raise serializers.ValidationError({
                "end_time": "值班結束時間必須晚於開始時間！"
            })

        # 🛑 防禦防線 2：時間衝突演算法 (Overlap Detection)
        # 尋找該醫護人員在資料庫中，是否有任何一筆排班滿足公式：
        # 新班開始時間 < 舊班結束時間 AND 舊班開始時間 < 新班結束時間
        conflicting_schedules = MedicalSchedule.objects.filter(
            staff=staff,
            start_time__lt=end_time,
            end_time__gt=start_time
        )

        # 🟢 如果是更新舊班表(Update)，要排除自己跟自己衝突的可能性
        if self.instance:
            conflicting_schedules = conflicting_schedules.exclude(id=self.instance.id)

        # 如果撈得到衝突的值班紀錄，一律狠心攔截！
        if conflicting_schedules.exists():
            raise serializers.ValidationError({
                "non_field_errors": f"排班衝突！該醫護人員在該時段已有安排其他值班。"
            })

        return data