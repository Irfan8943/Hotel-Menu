from django.db import models

# Create your models here.

class Menu(models.Model):
    food_name = models.CharField(max_length=20)
    token_no = models.IntegerField()
    style = models.CharField(max_length=20)
    price = models.IntegerField()