from django.db import models
from batches.models import Batch


class Test(models.Model):

    test_name = models.CharField(max_length=100)

    batch = models.ForeignKey(
        Batch,
        on_delete=models.CASCADE,
        related_name="tests"
    )

    date = models.DateField()

    max_marks = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.test_name} - {self.batch}"