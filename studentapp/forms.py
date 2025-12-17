from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'department', 'email', 'password']
        widgets = {
            'password': forms.PasswordInput(),
            'department': forms.Select(choices=[]),  # Will be populated from model
        }