# config/settings/local.py
from .base import *  # 引入 base.py 的所有基礎設定

# 開發環境專屬設定
DEBUG = True

ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# 開發環境資料庫 (使用 SQLite)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
