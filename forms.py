
from django import forms
from .models import Employee

class EmployeeForm(forms.ModelForm):

    class Meta:
        model = Employee

        fields = [
            'employee_name',
            'email',
            'phone',
            'gender',
            'department',
            'designation',
            'salary'
        ]

        widgets = {
            'employee_name': forms.TextInput(attrs={
                'placeholder': 'Enter employee name'
            }),

            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter email'
            }),

            'phone': forms.TextInput(attrs={
                'placeholder': 'Enter phone number'
            }),

            'gender': forms.Select(choices=[
                ('Male', 'Male'),
                ('Female', 'Female'),
                ('Other', 'Other')
            ]),

            'department': forms.TextInput(attrs={
                'placeholder': 'Enter department'
            }),

            'designation': forms.TextInput(attrs={
                'placeholder': 'Enter designation'
            }),

            'salary': forms.NumberInput(attrs={
                'placeholder': 'Enter salary'
            }),
        }
