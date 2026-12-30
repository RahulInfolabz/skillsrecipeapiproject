from django.db import models

# Create your models here.
class User(models.Model):
    username = models.CharField(max_length=60)
    email = models.EmailField()
    phone = models.BigIntegerField()
    password = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now=True)

