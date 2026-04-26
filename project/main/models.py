from django.db import models

class Brand(models.Model):
    name = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.name

class Car(models.Model):
    name = models.CharField(max_length=250)
    color = models.CharField(max_length=100)
    text = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='images/', blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created = models.DateTimeField(auto_created=True)
    updated = models.DateTimeField(auto_now=True)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)

    def __str__(self):
        return f" Name; {self.name}, color: {self.color}, price: {self.price}"
