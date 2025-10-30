from django.db import models
from datetime import datetime

# Create your models here.

class TodolistItem(models.Model):
    task_name = models.CharField(max_length=255)
    number = models.IntegerField(default=0)
    create_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.task_name


    
    
    
