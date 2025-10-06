from django.db import models

# Create your models here.

class ContactStore(models.Model):
    address = models.TextField()
    phone = models.CharField(max_length=13)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return "ContactInfo"