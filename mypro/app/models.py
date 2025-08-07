from django.db import models

# Create your models here.
class policy(models.Model):
    policyname=models.CharField(max_length=100)
    benefit=models.CharField(max_length=100)
    criteria=models.CharField(max_length=100)
    duration=models.TextField()