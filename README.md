# CS5394.Group4
CS5394.Group4
# School Management System (Lite Version)

This is a simplified Django-based School Management System that supports three types of users:

- **Admin**: Can log in, add students
- **Teacher**: Can log in and view their dashboard
- **Student**: Can log in and view their dashboard

---

## Features (First Iteration)

User Login (Admin / Teacher / Student)  
Admin can add student accounts  
Student and Teacher dashboards  

---

##  Setup Instructions

1. **Navigate to the project folder**
   ```bash
   cd "Group 4 Final/Group 4 Final/school_management_system"
   ```
   
3. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Mac/Linux
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser (admin)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Start the development server**
   python manage.py runserver
## Default URLs

- Login Page: `http://127.0.0.1:8000/login/`
- Add Student (Admin only): `http://127.0.0.1:8000/add_student/`
- Teacher Dashboard: `http://127.0.0.1:8000/teacher_dashboard/`
- Student Dashboard: `http://127.0.0.1:8000/student_dashboard/`

---

## Templates (in `templates/` folder)

- `login.html`: Basic login form
- `add_student.html`: Admin form to add new student users
- `teacher_dashboard.html`: Shown to teachers after login
- `student_dashboard.html`: Shown to students after login

---

## Future Iterations (Next Features)

- Assignment upload & grading
- Course enrollment views
- Password change/reset
- Profile management for users



