from django.db import models

class Contact(models.Model):
    name = models.CharField(max_length=100, unique=True)
    contact = models.CharField(max_length=15)
    location = models.CharField(max_length=100, default="Unknown")

    def __str__(self):
        return self.name