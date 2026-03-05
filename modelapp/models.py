from django.db import models

# Create your models here.
class Product(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()
    price=models.DecimalField(max_digits=10,decimal_places=2)
    stock=models.PositiveIntegerField()
    image=models.ImageField(upload_to='products/')
    is_available=models.BooleanField(default=True)
    create_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
class Student(models.Model):
    first_name = models.CharField(max_length=100)
    second_name = models.CharField(max_length=100)
    email_address = models.EmailField()
    date_of_birth = models.DateTimeField()
    image = models.ImageField(upload_to='student/')

    def __str__(self):
        return self.first_name

class UserRegistration(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    date_of_birth = models.DateTimeField()

    def __str__(self):
        return self.first_name  

class Motordealership(models.Model):
    name = models.CharField(max_length=100)
    cartype = models.CharField(max_length=50)    
    price = models.CharField()
    numberplate = models.CharField()

    def __str__(self):
        return self.name