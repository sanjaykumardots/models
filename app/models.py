from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile = models.CharField(max_length=15)
    department = models.CharField(max_length=50)
    
class Department(models.Model):
    name = models.CharField(max_length=50)
    location = models.CharField(max_length=100)
    
    class Meta:
        db_table = 'department'

def __str__(self):
        return self.name + " - " + self.location
    
    