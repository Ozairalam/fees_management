"""
Forms for student management.
"""
from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    """Form for creating and editing students."""
    
    class Meta:
        model = Student
        fields = ['name', 'roll_number', 'student_class', 'total_fees']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter student name'
            }),
            'roll_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter roll number'
            }),
            'student_class': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter class (e.g., 10th Grade)'
            }),
            'total_fees': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter total fees',
                'step': '0.01'
            }),
        }
