# views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import LoginForm, StudentForm
from django.contrib.auth.models import User
from .models import Student, Teacher

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if hasattr(user, 'teacher'):
                return redirect('teacher_dashboard')
            elif hasattr(user, 'student'):
                return redirect('student_dashboard')
            elif user.is_superuser:
                return redirect('/admin/')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

@login_required
def teacher_dashboard(request):
    return render(request, 'teacher_dashboard.html')

@login_required
def student_dashboard(request):
    return render(request, 'student_dashboard.html')

@login_required
def add_student(request):
    if not request.user.is_superuser:
        return redirect('login')
    if request.method == 'POST':
        user = User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )
        student = Student(
            user=user,
            roll_number=request.POST['roll_number'],
            course=request.POST['course']
        )
        student.save()
        return redirect('login')
    return render(request, 'add_student.html')

