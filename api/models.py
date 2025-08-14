from django.db import models

# Create your models here.
class Currency(models.Model):
    code = models.CharField(max_length=3, unique=True) 
    name = models.CharField(max_length=50)              
    symbol = models.CharField(max_length=5, blank=True)
    country = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.code} - {self.name}"
