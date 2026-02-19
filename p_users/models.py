from django.db import models
from django.contrib.auth.models import *

# Create your models here.

class User(AbstractUser):
    phone = models.CharField(null=True,blank=True)
    city = models.CharField(max_length=100,null=True,blank=True)
    country = models.CharField(max_length=100,null=True,blank=True)
    profile_picture = models.ImageField(upload_to='img', blank=True, null=True)

    def __str__(self):
        return self.username

