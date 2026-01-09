# tracking/models.py
from django.db import models

class QueryLog(models.Model):
    sql = models.TextField()
    request_id = models.CharField(max_length=36)
    api_path = models.CharField(max_length=255)
    view = models.CharField(max_length=255)
    stack = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
