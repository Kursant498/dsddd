from rest_framework import serializers
from app.settings.models import Task
from django.utils import timezone


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = (
            "id", "title", "description",
            "deadline", "priority", "created_at",
        )
    
    def validate_title(self, value):
        if len(value) < 5:
            raise("Название должно содержать не менее 5 символов")
        return value
    
    def validate_descrption(self, value):
        if len(value) < 10:
            raise("Описани едолжно содержать не менее 10 символов")
        return value
    
    def validate_deadline(self, value):
        if value and value < timezone.now():
            raise serializers.ValidationError(
                "Дедлайн не может быть в прошлом времени!"
            )
        return value
    
    def validate_priority(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError(
                "Приоритет должен быть от 1 до 5"
            )
        return value
