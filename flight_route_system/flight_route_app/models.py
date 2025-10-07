from django.db import models

# Create your models here.

class Airports(models.Model):
    code = models.CharField(max_length=20,unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.code


class Routes(models.Model):
    position_choices = (
        ('left','Left'),
        ('right','Right')
    )
    departure = models.ForeignKey(Airports,on_delete=models.CASCADE,related_name='departure')
    destination = models.ForeignKey(Airports,on_delete=models.CASCADE,related_name='destination')
    position = models.CharField(max_length=15,choices=position_choices)
    duration = models.DecimalField(max_digits=10,decimal_places=1)
    created_at = models.DateTimeField(auto_now_add=True)
