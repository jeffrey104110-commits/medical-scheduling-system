# apps/medical_sop/serializers.py
from rest_framework import serializers
from .models import MedicalSOP

class MedicalSOPSerializer(serializers.ModelSerializer):
    # 唯讀欄位：發布人和時間由後端自動帶入，不允許前端透過 JSON 篡改
    author_name = serializers.ReadOnlyField(source='author.username')
    created_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S", read_only=True)

    class Meta:
        model = MedicalSOP
        fields = ['id', 'title', 'content', 'version', 'department', 'author_name', 'created_at']

    def create(self, validated_data):
        # 從 API 視圖傳進來的 context 中抓取目前登入的 user
        validated_data['author'] = self.context['request'].user
        return super().create(validated_data)

