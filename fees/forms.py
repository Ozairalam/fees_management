"""
Forms for fee payment management.
"""
from django import forms
from .models import FeePayment
from students.models import Student


class FeePaymentForm(forms.ModelForm):
    """Form for recording fee payments."""
    
    class Meta:
        model = FeePayment
        fields = ['student', 'amount_paid', 'payment_date', 'payment_mode', 'remarks']
        widgets = {
            'student': forms.Select(attrs={
                'class': 'form-select'
            }),
            'amount_paid': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter amount',
                'step': '0.01'
            }),
            'payment_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'payment_mode': forms.Select(attrs={
                'class': 'form-select'
            }),
            'remarks': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Optional remarks',
                'rows': 3
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Order students by roll number
        self.fields['student'].queryset = Student.objects.all().order_by('roll_number')
