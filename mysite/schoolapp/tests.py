from django.test import TestCase
from django.test import TestCase, Client
from django.contrib.auth.models import User
from .models import Student, Teacher

class AuthTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.admin = User.objects.create_superuser('admin', 'admin@test.com', 'adminpass')
        self.student_user = User.objects.create_user('student1', password='studpass')
        Student.objects.create(user=self.student_user, roll_number='101', course='Math')
        
    def test_admin_login(self):
        response = self.client.post('/login/', {'username': 'admin', 'password': 'adminpass'})
        self.assertEqual(response.status_code, 302)  # Should redirect

    def test_student_login(self):
        response = self.client.post('/login/', {'username': 'student1', 'password': 'studpass'})
        self.assertEqual(response.status_code, 302)
    
    def test_teacher_login(self):
        response = self.client.post('/login/', {'username': 'teacher1', 'password': 'teachpass'})
        self.assertEqual(response.status_code, 302)

