"""
Fee payment model for tracking student fee payments.
Links payments to students and tracks payment details.
"""
from django.db import models


class FeePayment(models.Model):
    """Model representing a fee payment made by a student."""
    
    PAYMENT_MODE_CHOICES = [
        ('cash', 'Cash'),
        ('card', 'Card'),
        ('upi', 'UPI'),
        ('bank_transfer', 'Bank Transfer'),
        ('cheque', 'Cheque'),
    ]

    student = models.ForeignKey(
        'students.Student',
        on_delete=models.CASCADE,
        related_name='payments',
        help_text="Student who made the payment"
    )
    amount_paid = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Amount paid in this transaction"
    )
    payment_date = models.DateField(help_text="Date of payment")
    payment_mode = models.CharField(
        max_length=20,
        choices=PAYMENT_MODE_CHOICES,
        default='cash',
        help_text="Mode of payment"
    )
    remarks = models.TextField(blank=True, null=True, help_text="Optional remarks")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-payment_date', '-created_at']
        verbose_name = 'Fee Payment'
        verbose_name_plural = 'Fee Payments'

    def __str__(self):
        return f"{self.student.name} - ₹{self.amount_paid} on {self.payment_date}"
