# CS5394.Group4 – School Management System

This is a Django-based **School Management System** designed to manage academic workflows involving Admins, Teachers, and Students. It includes functionality for authentication, assignments, grading, communication, and enrollment management.

## 👥 User Roles

### 🔐 Admin
- Full control of the system
- Create/update/delete teacher and student accounts
- Manage courses and assignments

### 👨‍🏫 Teacher
- Login to dashboard
- Upload assignments and resources
- Grade student submissions
- Post replies to student comments


### 👨‍🎓 Student
- Login to dashboard
- View available and enrolled courses
- Submit assignments
- Communicate with teachers via comments (public/private)

---

## 🚀 Setup Instructions

### 1. Clone the Repository
```bash
git clone https://git.txstate.edu/hij19/CS5394.Group4.git
cd mysite
```

### 2. Create and Activate Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate   # Windows
# OR
source venv/bin/activate  # macOS/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Apply Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Admin)
```bash
python manage.py createsuperuser
```

### 6. Start Development Server
```bash
python manage.py runserver
```

---

## 🌐 Default URLs

| Page               | URL                                  |
|--------------------|---------------------------------------|
| Login Page         | `http://127.0.0.1:8000/login/`        |
| Admin Dashboard    | `http://127.0.0.1:8000/admin/`        |
| Teacher Dashboard  | `http://127.0.0.1:8000/teacher_page/` |
| Student Dashboard  | `http://127.0.0.1:8000/stu_course/`   |

---

## 📦 Features
- Admin, Teacher, and Student login
- Role-based dashboards
- Teacher uploads and grading
- Student assignment submission
- Public and private comments
- Course enrollment & management

---

## 📄 Testing
- Unit tests for views, models, and workflows
- GUI testing using manual inspection
- Acceptance testing mapped to story cards

Run all tests with:
```bash
python manage.py test
```

---

## 🧑‍💻 Contributors
- Amrutha Damera: story cards - 2, 5, 7, 8, 9, 13
- Akshitha Addagatla: story cards - 1, 7, 8, 9, 11
- Surya Teja Ambati: story cards - 3, 6, 8, 11, 12
- Wasy: story cards - 4, 5, 6, 8, 10

> For more information, refer to the documentation or contact the maintainers.
