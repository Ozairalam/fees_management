"""
Student model for the fees management system.
Stores student information including name, roll number, class, and total fees.
"""
from django.db import models
from django.db.models import Sum


class Student(models.Model):
    """Model representing a student in the system."""
    
    name = models.CharField(max_length=100, help_text="Full name of the student")
    roll_number = models.CharField(max_length=20, unique=True, help_text="Unique roll number")
    student_class = models.CharField(max_length=50, verbose_name="Class", help_text="Student's class/grade")
    total_fees = models.DecimalField(max_digits=10, decimal_places=2, help_text="Total fees for the student")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['roll_number']
        verbose_name = 'Student'
        verbose_name_plural = 'Students'

    def __str__(self):
        return f"{self.roll_number} - {self.name}"

    @property
    def fees_paid(self):
        """Calculate total fees paid by the student."""
        total = self.payments.aggregate(total=Sum('amount_paid'))['total']
        return total or 0

    @property
    def pending_fees(self):
        """Calculate pending fees for the student."""
        return self.total_fees - self.fees_paid
