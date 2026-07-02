from django.db import models

class Genere(models.Model):
    genere=models.CharField(max_length=30)
    def __str__(self):
        return f"{self.id} - {self.genere}"

class Book(models.Model):
    name=models.CharField(max_length=100)
    volume=models.CharField(max_length=10)
    author=models.CharField(max_length=100)
    quantity=models.PositiveIntegerField()
    category=models.ForeignKey(Genere,on_delete=models.CASCADE,related_name='books')
    def __str__(self):
        return f"{self.name}  v - {self.volume}"