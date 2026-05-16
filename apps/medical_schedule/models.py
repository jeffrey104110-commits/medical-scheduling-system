# apps/medical_schedule/models.py
from django.db import models
from medical_auth.models import CustomUser
from medical_sop.models import TimeStampedModel  

class MedicalSchedule(TimeStampedModel):
    """
    醫護人員排班資料表
    """
    staff = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="schedules",
        verbose_name="排班醫護人員"
    )
    start_time = models.DateTimeField(verbose_name="值班開始時間")
    end_time = models.DateTimeField(verbose_name="值班結束時間")
    notes = models.CharField(max_length=255, blank=True, verbose_name="排班備註/工作內容")

    class Meta:
        db_table = 'medical_schedule'
        ordering = ['start_time']  # 預設按值班開始時間由早到晚排序

    def __str__(self):
        return f"{self.staff.username} : {self.start_time.strftime('%m/%d %H:%M')} ~ {self.end_time.strftime('%H:%M')}"

