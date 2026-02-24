# School Management System

A comprehensive Django-based web application designed to streamline academic workflows and facilitate seamless communication between administrators, teachers, and students. This system provides a centralized platform for course management, assignment handling, grading, and student-teacher interactions.

## 🎯 Overview

The School Management System is a full-featured educational platform that automates and digitizes core academic processes. It enables educational institutions to manage courses, assignments, student enrollments, and academic communications through an intuitive web interface with role-based access control.

## ✨ Key Features

### 🔐 Authentication & User Management
- **Role-based Access Control**: Separate dashboards and functionalities for Admins, Teachers, and Students
- **Secure Session Management**: Django session-based authentication system
- **Profile Management**: User profiles with customizable profile pictures and email integration
- **Password Management**: Self-service password change functionality for all user types

### 📚 Course Management
- **Course Creation & Administration**: Admins can create and manage courses with detailed information
- **Course Enrollment**: Students can browse available courses and enroll/unenroll with seat availability tracking (30 seats per course)
- **Course Information**: Display course details including instructor, schedule, and location
- **Enrollment Tracking**: Real-time monitoring of course capacity and student enrollments

### 📝 Assignment System
- **Assignment Creation**: Teachers can create assignments with due dates, descriptions, and file attachments
- **Assignment Submission**: Students can submit assignments with file uploads and track submission status
- **Due Date Management**: Automatic calculation of days remaining until assignment deadlines
- **Resource Sharing**: Teachers can attach resources and materials to assignments

### 📊 Grading & Evaluation
- **Automated Grading Interface**: Teachers can grade student submissions with custom point scales
- **Grade Comments**: Detailed feedback system with grading comments for each submission
- **Grade Tracking**: Students can view their grades across all enrolled courses
- **Grade History**: Complete grade history and performance tracking

### 💬 Communication Features
- **Public Comments**: Open discussion threads on assignments for class-wide communication
- **Private Comments**: Direct private messaging between students and teachers
- **Threaded Replies**: Nested comment system supporting replies and discussions
- **Real-time Updates**: Instant notification system for new comments and replies

### 👥 User Dashboards
- **Admin Dashboard**: Comprehensive system administration and user management
- **Teacher Dashboard**: Course overview, assignment management, and grading interface
- **Student Dashboard**: Enrolled courses, assignment submissions, grades, and communication hub

## 🛠️ Technology Stack

- **Backend Framework**: Django 5.1.7
- **Database**: SQLite (development) / PostgreSQL (production-ready)
- **Frontend**: HTML5, CSS3, JavaScript
- **File Storage**: Django FileSystemStorage for assignments and profile pictures
- **Authentication**: Django session-based authentication
- **Template Engine**: Django Templates

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.8 or higher
- pip (Python package manager)
- Git (for cloning the repository)

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Wasay-Dev100/School-Management-System.git
cd School-Management-System/mysite
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install django==5.1.7
# Add other dependencies as needed based on your requirements
```

### 4. Database Setup

```bash
# Create database migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

### 5. Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account with username, email, and password.

### 6. Run Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## 🌐 Application URLs

| Page | URL |
|------|-----|
| Home/Index | `http://127.0.0.1:8000/` |
| Login Page | `http://127.0.0.1:8000/login/` |
| Admin Dashboard | `http://127.0.0.1:8000/admin/` |
| Teacher Dashboard | `http://127.0.0.1:8000/teacher_page/` |
| Student Dashboard | `http://127.0.0.1:8000/stu_course/` |
| Available Courses | `http://127.0.0.1:8000/courses/` |
| Profile | `http://127.0.0.1:8000/profile/` |
| Settings | `http://127.0.0.1:8000/settings/` |

## 📖 Usage Guide

### For Administrators

1. **Access Admin Panel**: Log in through Django admin interface (`/admin/`)
2. **User Management**: Create, update, or delete teacher and student accounts
3. **Course Management**: Create and manage courses, assign teachers
4. **System Oversight**: Monitor system activity and user interactions

### For Teachers

1. **Login**: Access teacher dashboard using Teacher ID and password
2. **Course Management**: View assigned courses and manage course content
3. **Assignment Creation**: Create assignments with due dates, descriptions, and attachments
4. **Grading**: Review student submissions and assign grades with feedback
5. **Communication**: Respond to student comments (public and private)
6. **Resource Sharing**: Upload course materials and resources

### For Students

1. **Login**: Access student dashboard using Student ID and password
2. **Course Enrollment**: Browse and enroll in available courses
3. **Assignment Submission**: Submit assignments before due dates
4. **Grade Viewing**: View grades and feedback from teachers
5. **Communication**: Post questions and comments on assignments
6. **Profile Management**: Update profile information and profile picture

## 🧪 Testing

The project includes comprehensive test coverage:

- **Unit Tests**: Test individual components (models, views, forms)
- **Integration Tests**: Test complete workflows and user interactions
- **GUI Testing**: Manual inspection and acceptance testing

Run all tests with:

```bash
python manage.py test
```

## 📁 Project Structure

```
mysite/
├── mysite/                 # Django project settings
│   ├── settings.py         # Project configuration
│   ├── urls.py            # Main URL routing
│   └── wsgi.py            # WSGI configuration
├── schoolapp/             # Main application
│   ├── models.py          # Database models
│   ├── views.py           # View logic
│   ├── urls.py            # App URL routing
│   ├── forms.py           # Form definitions
│   ├── admin.py           # Admin configuration
│   ├── templates/         # HTML templates
│   └── migrations/        # Database migrations
├── media/                 # User-uploaded files
├── db.sqlite3             # SQLite database
└── manage.py              # Django management script
```

## 🔒 Security Considerations

- **Session Security**: Django's built-in session framework for secure authentication
- **CSRF Protection**: Cross-site request forgery protection enabled
- **File Upload Validation**: Secure file handling for assignments and profile pictures
- **Password Storage**: Secure password handling (consider upgrading to hashed passwords in production)

> **Note**: For production deployment, ensure to:
> - Set `DEBUG = False`
> - Configure proper `ALLOWED_HOSTS`
> - Use environment variables for `SECRET_KEY`
> - Implement proper password hashing
> - Use a production-grade database (PostgreSQL)
> - Configure proper static file serving
> - Set up HTTPS/SSL

## 🤝 Contributing

This project was developed as part of CS5394 Group 4. Contributions and improvements are welcome!

### Contributors

- **Amrutha Damera**: Story cards - 2, 5, 7, 8, 9, 13
- **Akshitha Addagatla**: Story cards - 1, 7, 8, 9, 11
- **Teja Sri Ambati**: Story cards - 3, 6, 8, 11, 12
- **Wasay Mohammed Abdul**: Story cards - 4, 5, 6, 8, 10

## 📄 License

This project is developed for academic purposes as part of CS5394 coursework.

## 🔮 Future Enhancements

- Email notification system for assignments and grades
- Real-time chat functionality
- Advanced analytics and reporting
- Mobile-responsive design improvements
- Integration with external learning management systems
- Automated assignment deadline reminders
- Grade export functionality (CSV/PDF)
- Advanced search and filtering capabilities

## 📞 Support

For issues, questions, or contributions, please open an issue on the GitHub repository.

---

**Developed with ❤️ using Django**
