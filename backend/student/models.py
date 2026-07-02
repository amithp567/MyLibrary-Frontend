from django.db import models

class Department(models.Model):
    name=models.CharField(max_length=100)
    block=models.CharField(max_length=20)
    def __str__(self):
        return self.name

class Student(models.Model):
    name=models.CharField(max_length=20)
    age=models.IntegerField()
    reg_no=models.CharField(max_length=10)
    department=models.ForeignKey(Department,on_delete=models.CASCADE,related_name='students')
    def __str__(self):
        return self.name