from django.db import models
from students.models import Student


class StudentInfo(models.Model):

    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE,
        related_name="info"
    )

    age = models.IntegerField()

    focus = models.CharField(max_length=20, null=True, blank=True)

    jee_marks = models.IntegerField(null=True, blank=True)
    board_marks = models.IntegerField(null=True, blank=True)

    school_name = models.CharField(max_length=150, null=True, blank=True)

    address = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.student.name} Info"