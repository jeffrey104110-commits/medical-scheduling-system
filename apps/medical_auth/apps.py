from django.apps import AppConfig

class MedicalAuthConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'    # 🟢 這裡也要是 django.db.models
    name = 'medical_auth'  # 因為你在 base.py 已經把 apps/ 加入搜尋路徑，這裡直接寫 App 名稱即可
