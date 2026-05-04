from django.db import models
from courses.models import Course


class Batch(models.Model):

    batch_name = models.CharField(max_length=100)

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="batches"
    )

    start_date = models.DateField()
    end_date = models.DateField()

    start_time = models.TimeField()
    end_time = models.TimeField()

    room_number = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.batch_name