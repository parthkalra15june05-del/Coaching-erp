from django.db import models
from students.models import Student
from tests.models import Test


class Result(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="results"
    )

    test = models.ForeignKey(
        Test,
        on_delete=models.CASCADE,
        related_name="results"
    )

    marks_obtained = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ["student", "test"]

    def __str__(self):
        return f"{self.student.name} - {self.test.test_name}"