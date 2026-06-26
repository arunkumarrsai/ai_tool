from django.db import models

# Create your models here.
class USERDETAILS(models.Model):
    EMAIL=models.CharField(max_length=20)
    USERNAME=models.CharField(max_length=20)
    MOBILE=models.IntegerField()
    PASSWORD=models.CharField(max_length=20)