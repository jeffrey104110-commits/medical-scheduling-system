from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),


    # 🟢 將醫護權限 App 的路由串接進來，加上統一的 api 控管前綴
    path('api/auth/', include('medical_auth.urls')),

    path('api/sop/', include('medical_sop.urls')),  # 🟢 新增：將 SOP 知識庫路由串接進來
    
    path('api/schedule/', include('medical_schedule.urls')),  # 🟢 拼上排班模組總路由！

]

