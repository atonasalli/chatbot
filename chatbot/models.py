from django.db import models

# Create your models here.
from django.db import models


class FAQ(models.Model):
    CATEGORY_CHOICES = [
        ('admission', 'Admission'),
        ('courses', 'Courses'),
        ('fees', 'Fees'),
        ('examination', 'Examination'),
        ('scholarship', 'Scholarship'),
        ('general', 'General'),
    ]

    question = models.CharField(max_length=500)
    answer = models.TextField()
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='general'
    )
    keywords = models.CharField(max_length=500, blank=True)

    def __str__(self):
        return self.question


class ChatHistory(models.Model):
    user_message = models.TextField()
    bot_response = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user_message[:50]