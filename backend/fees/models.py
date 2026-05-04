from django.db import models
from students.models import Student

class Fee(models.Model):
    fees_id = models.AutoField(primary_key=True)
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="fees"
    )
    total_amount = models.IntegerField()
    paid_amount = models.IntegerField()
    pending_amount = models.IntegerField(editable=False,default=0)
    payment_date = models.DateField()
    PAYMENT_CHOICES = [
        ("cash", "Cash"),
        ("upi", "UPI"),
        ("card", "Card"),
        ("bank", "Bank Transfer"),
        ("check,Check"),
    ]
    receipt_no = models.CharField(
        max_length=20,
        unique=True,
        editable=False
    )

    def save(self, *args, **kwargs):
        # Auto calculate pending amount
        self.pending_amount = self.total_amount - self.paid_amount

        # Generate receipt number only once
        if not self.receipt_no:
            self.receipt_no = f"RCPT-{uuid.uuid4().hex[:8].upper()}"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student} - {self.receipt_no}"