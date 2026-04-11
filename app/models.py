from django.db import models

class Model(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Car(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    model = models.ForeignKey(Model, on_delete=models.CASCADE)


    def __str__(self):
        return self.name
    