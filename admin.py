
# admin.py
from django.contrib import admin
from .models import Student, Teacher

admin.site.register(Student)
admin.site.register(Teacher)

# forms.py
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from .models import Student

class LoginForm(AuthenticationForm):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['roll_number', 'course']
