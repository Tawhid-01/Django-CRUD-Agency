from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.
class UserModel(AbstractUser):
    phone = models.CharField(max_length=15)
    nid = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.username
    

class AgencyModel(models.Model):
    name = models.CharField(max_length=200)
    mobile = models.CharField(max_length=200)
    address = models.TextField(max_length=200)
    email = models.EmailField(max_length=200)

    def __str__(self):
        return self.name
    
class ServiceModel(models.Model):
    title = models.CharField(max_length=200)
    duration = models.IntegerField()
    price = models.IntegerField()

    def __str__(self):
        return self.name