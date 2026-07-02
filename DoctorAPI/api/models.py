from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience = models.IntegerField()
    qualification = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    hospital = models.CharField(max_length=100)
    fees = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return self.name
