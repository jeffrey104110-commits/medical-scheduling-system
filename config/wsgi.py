import os
from django.core.wsgi import get_wsgi_application

# 正式環境通常預設走 production 設定
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.production')

application = get_wsgi_application()

