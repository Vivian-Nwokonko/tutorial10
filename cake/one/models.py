from django.db import models

# Create your models here.
class Info(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='product_images/')

    def __str__(self):
        return self.name
    
class Reward(models.Model):
    title = models.CharField(max_length=200)
    date = models.CharField(max_length=100)

    def __str__(self):
        return self.title
