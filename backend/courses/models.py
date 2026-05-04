from django.db import models


class Course(models.Model):

    course_name = models.CharField(max_length=100)

    duration = models.CharField(max_length=50)
    # Example: 6 months, 1 year

    fees = models.IntegerField()

    description = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.course_name