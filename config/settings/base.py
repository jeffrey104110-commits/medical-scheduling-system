import os
from pathlib import Path
import sys

# 1. 重新計算 BASE_DIR
# 原本在 config/ settings.py 時是 .parent.parent (往上兩層)
# 現在在 config/settings/base.py，必須是 .parent.parent.parent (往上三層) 才能指到專案根目錄
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# 2. 關鍵：將 apps 目錄加入到 Python 的搜尋路徑中
sys.path.insert(0, os.path.join(BASE_DIR, 'apps'))

# 3. 安全設定（基礎版，敏感資料之後會移到 local.py 或 .env）
SECRET_KEY = 'django-insecure-your-custom-secret-key-here'
DEBUG = True
ALLOWED_HOSTS = []

# 4. 應用程式定義 (Application definition)
INSTALLED_APPS = [
    # Django 內建套件
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

     # 3rd Party 套件 (第三方套件)
    'rest_framework',  # 🟢 註冊 DRF
    'rest_framework_simplejwt',
    
    # Your Apps (你自己寫的功能)
    'medical_auth',

    'medical_sop',  # 🟢 註冊新的 SOP 模組

    'medical_schedule',  # 🟢 註冊排班模組
        
    
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# 5. 根目錄 URL 與 WSGI 設定
ROOT_URLCONF = 'config.urls'
WSGI_APPLICATION = 'config.wsgi.application'

# 6. 範本設定 (Templates)
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')], # 預留全域模板目錄
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# 7. 預設資料庫設定 (開發用 SQLite，正式上線可在 local/prod.py 覆蓋)
DATABASES = {
    'default': {
        'ENVIRONMENT_VARIABLE': 'default',
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# 8. 密碼驗證
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# 9. 語言與時區設定（調整為台灣習慣設定）
LANGUAGE_CODE = 'zh-hant'
TIME_ZONE = 'Asia/Taipei'
USE_I18N = True
USE_TZ = True

# 10. 靜態檔案設定 (CSS, JavaScript, Images)
STATIC_URL = 'static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'   

# 格式為 'app_name.Model_Name'
AUTH_USER_MODEL = 'medical_auth.CustomUser'

# config/settings/base.py

# 配置 Django Rest Framework 的全域行為
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    )
}
