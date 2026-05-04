from django.db import models

class Expense(models.Model):
    title = models.CharField(max_length=100)
    amount = models.IntegerField()
    spent_on = models.DateField()
    description = models.TextField()