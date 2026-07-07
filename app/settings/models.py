from django.db import models

# Create your models here.
class Task(models.Model):
    title = models.CharField(
        max_length=150
    )

    description = models.TextField(
        verbose_name="Описание"
    )

    is_completed = models.BooleanField(
        default=False
    )

    priority = models.IntegerField(
        verbose_name="Приоритет"
    )

    deadline = models.DateField(
        verbose_name="Дедлайн"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title
