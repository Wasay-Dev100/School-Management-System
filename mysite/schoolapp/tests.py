from django.test import TestCase, Client
from django.urls import reverse

from schoolapp.models import Teacher_login_informa
from schoolapp.models import Student, Student_courses_with_Teacher_name

class StudentViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.teacher = Teacher_login_informa.objects.create(
            Teacher_ID="t001",
            Teacher_Name="Dr. Smith",
            Teacher_pass="secure123"
)
        self.course = Student_courses_with_Teacher_name.objects.create(
            course="Math 101",
            Teacher_ID = self.teacher
            #instructor="Dr. Smith",
            
            #schedule="Mon-Wed 10AM",
            #location="Room 101"
        )
        self.student = Student.objects.create(
            Student_ID="stu123",
            Student_Name="John",
            Student_pass="pass",
            course=self.course  
        )
        session = self.client.session
        session["Stu_id"] = self.student.Student_ID
        session["Stu_name"] = self.student.Student_Name
        session.save()

    def test_stu_course_view(self):
        response = self.client.get(reverse("stu_course"))
        self.assertEqual(response.status_code, 302)

    def test_update_password_stu_view(self):
        response = self.client.post(reverse("update_change_password_stu", args=[self.student.Student_ID]), {
            "old_pass": "pass",
            "new_pass": "newpass"
        })
        self.assertIn(response.status_code, [200, 302])

    def test_my_enrolled_courses_view(self):
        response = self.client.get(reverse("my_courses"))
        self.assertEqual(response.status_code, 200)



class TeacherViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.teacher = Teacher_login_informa.objects.create(Teacher_ID="teach123", Teacher_Name="Mr. Smith", Teacher_pass="pass")
        session = self.client.session
        session["Teacher_id"] = self.teacher.Teacher_ID
        session["Teacher_name"] = self.teacher.Teacher_Name
        session["Teacher_pass"] = self.teacher.Teacher_pass
        session.save()

    def test_sir_course_view(self):
        response = self.client.get(reverse("sir_course"))
        self.assertEqual(response.status_code, 302)

    '''def test_grading_page_view(self):
        response = self.client.get(reverse("grading_page"))
        self.assertIn(response.status_code, [200, 302])'''
class AdminGenericViewsTest(TestCase):
    def setUp(self):
        self.client = Client()

    def test_index_view(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)

    def test_login_logout(self):
        response = self.client.post(reverse("login"), {"log_ID": "dummy", "log_password": "pass"})
        self.assertIn(response.status_code, [200, 302])
        response = self.client.get(reverse("logout"))
        self.assertEqual(response.status_code, 302)
