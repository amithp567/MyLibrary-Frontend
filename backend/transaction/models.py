from django.db import models
from django.utils import timezone

class Transaction(models.Model):
    student=models.ForeignKey("student.Student",on_delete=models.CASCADE,related_name='transactions')
    book=models.ForeignKey("book.Book",on_delete=models.CASCADE,related_name='transactions')
    taken_date=models.DateTimeField()
    submission_date=models.DateTimeField()
    submitted_date=models.DateTimeField(null=True)
    transaction_id=models.CharField(max_length=20,unique=True,blank=True)
    is_active=models.BooleanField(default=True)
    def __str__(self):
        return f"{self.transaction_id} by {self.student.name} on taking the book {self.book.name}."
    def save(self,*args,**kwargs):
        if not self.transaction_id:
            count=10000+Transaction.objects.count()
            date=timezone.now().strftime('%y%m%d')
            self.transaction_id=f'TRX{date}{count}'
        super().save(*args,**kwargs)