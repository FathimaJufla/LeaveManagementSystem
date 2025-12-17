from django import forms
from .models import Teacher

class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['name', 'department', 'email', 'password']
        widgets = {
            'password': forms.PasswordInput(),
            'department': forms.Select(choices=[]),  # Will be populated from model
        }