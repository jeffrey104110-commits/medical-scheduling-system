#!/usr/bin/env python
import os
import sys

def main():
    """Django 命令列工具主入口"""
    # 關鍵：將預設設定檔手動修正並指向 config.settings.local
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.local')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "無法匯入 Django。請確保它已正確安裝在虛擬環境中。"
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()