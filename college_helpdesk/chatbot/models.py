from django.db import models

class ChatResponse(models.Model):
    keyword = models.CharField(max_length=200)
    response = models.TextField()

    def __str__(self):
        return self.keyword