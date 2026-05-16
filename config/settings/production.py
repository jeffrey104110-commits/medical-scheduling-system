# config/settings/production.py
import os
from .base import *  # 引入 base.py 的所有基礎設定

# 正式環境安全設定
DEBUG = False

ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', '').split(',')

# 生產環境嚴格安全資安配置
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

