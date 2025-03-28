from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Student, Teacher
from .forms import LoginForm

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                if hasattr(user, 'student'):
                    return redirect('/student_dashboard/')
                elif hasattr(user, 'teacher'):
                    return redirect('/teacher_dashboard/')
                elif user.is_superuser:
                    return redirect('/admin/')
    else:
        form = LoginForm()
    return render(request, "login.html", {"form": form})
def logout_view(request):
    logout(request)
    return redirect('/login/')
