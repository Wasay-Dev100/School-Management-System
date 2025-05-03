# CS5394.Group4
CS5394.Group4
# School Management System 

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

1. **Navigate to the extracted folder or clone the repo** 
   ```bash
   git clone https://git.txstate.edu/hij19/CS5394.Group4.git
   cd 
   ```
   
3. **Create a virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # Mac/Linux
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
- Admin Dashboard: `http://127.0.0.1:8000/admin/`
- Teacher Dashboard: `http://127.0.0.1:8000/teacher_dashboard/`
- Student Dashboard: `http://127.0.0.1:8000/student_dashboard/`

---




