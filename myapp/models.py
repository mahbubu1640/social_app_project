from django.db import models

# Create your models here.


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    college = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    






# class Product(models.Model):
#     name = models.CharField(max_length=200)
#     price = models.PositiveIntegerField()
    

#     def __str__(self):
#         return self.name
