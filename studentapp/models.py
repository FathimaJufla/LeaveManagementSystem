from django.db import models

# Create your models here.

DEPARTMENT_CHOICES = [
    ('FS A','FS A'),
    ('FS B', 'FS B'),
    ('FS C', 'FS C'),

]

class Student(models.Model):
    name = models.CharField(max_length=30)
    department = models.CharField(max_length=30, choices=DEPARTMENT_CHOICES)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
