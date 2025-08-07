from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class UserProfile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)

    #addition Fields
    address = models.CharField(max_length=200)
    street = models.CharField(max_length=10)
    city = models.CharField(max_length=10)
    zipcode = models.IntegerField()
    user_img = models.ImageField(upload_to='userimg',blank=True,null=True)
