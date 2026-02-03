from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='students/')

    def __str__(self):
        return self.name

# Create your models here.
