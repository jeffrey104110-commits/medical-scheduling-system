from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    # 透過 TextChoices 定義醫院的職位角色
    class Role(models.TextChoices):
        DOCTOR = 'DOCTOR', '醫師'
        NURSE = 'NURSE', '護理師'
        ADMIN = 'ADMIN', '行政人員'
        MANAGER = 'MANAGER', '部門主管'

    # 透過 TextChoices 定義醫院的科別/部門
    class Department(models.TextChoices):
        ER = 'ER', '急診室'
        ICU = 'ICU', '加護病房'
        OPD = 'OPD', '門診部'
        ADMIN = 'ADMIN', '行政處'

    # 新增自定義欄位
    # 🔴 注意：下面三個欄位的參數都要改成 max_length
    role = models.CharField(
        max_length=20,  # 修改這裡
        choices=Role.choices,
        default=Role.ADMIN,
        verbose_name="職位角色"
    )
    
    department = models.CharField(
        max_length=20,  # 修改這裡
        choices=Department.choices,
        default=Department.ADMIN,
        verbose_name="所屬部門"
    )

    employee_id = models.CharField(
        max_length=10,   # 修改這裡
        unique=True, 
        blank=True, 
        null=True, 
        verbose_name="員工編號"
    )

    class Meta:
        db_table = 'medical_user'  # 自定義資料庫資料表名稱

