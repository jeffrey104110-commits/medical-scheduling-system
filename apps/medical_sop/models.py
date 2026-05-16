# apps/medical_sop/models.py
from django.db import models
from medical_auth.models import CustomUser 

class TimeStampedModel(models.Model):
    """
    抽象基底模型：自動提供時間戳記
    """
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="建立時間")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="最後更新時間")

    class Meta:
        abstract = True  # 🟢 關鍵：告訴 Django 這張是抽象表，不要單獨幫它建實體資料表！


class MedicalSOP(TimeStampedModel):
    """
    醫療急症處置 SOP 資料表
    """
    title = models.CharField(max_length=100, verbose_name="SOP 標題")
    content = models.TextField(verbose_name="SOP 詳細步驟內容")
    version = models.CharField(max_length=10, default="v1.0", verbose_name="版本號")
    
    # 關聯到醫療用戶表的部門選擇，用來做跨科別隔離
    department = models.CharField(
        max_length=20,
        choices=CustomUser.Department.choices,
        verbose_name="適用科別/部門"
    )
    
    # 記錄是哪位醫護人員上傳/編修的
    author = models.ForeignKey(
        CustomUser,
        on_delete=models.SET_NULL,
        null=True,
        related_name="uploaded_sops",
        verbose_name="發布人"
    )

    class Meta:
        db_table = 'medical_sop'
        ordering = ['-created_at']  # 預設按最新時間排序

    def __str__(self):
        return f"[{self.department}] {self.title} ({self.version})"

