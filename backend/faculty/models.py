from django.db import models


class Faculty(models.Model):

    name = models.CharField(max_length=100)

    subject = models.CharField(max_length=100)

    phone = models.CharField(max_length=15)

    email = models.EmailField(unique=True)

    qualification = models.CharField(max_length=100, blank=True, null=True)

    experience_years = models.IntegerField(blank=True, null=True)

    joining_date = models.DateField()

    salary = models.IntegerField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name