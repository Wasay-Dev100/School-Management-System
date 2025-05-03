from django.test import TestCase, Client
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from schoolapp.models import (
    Teacher_login_informa, Student, Student_courses_with_Teacher_name,
    Enrollment, Teacher_Assignment_upload_File, Assignment_Comments
)



class StudentViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.teacher = Teacher_login_informa.objects.create(
            Teacher_ID="t001", Teacher_Name="Dr. Smith", Teacher_pass="secure123"
        )
        self.course = Student_courses_with_Teacher_name.objects.create(
            course="Math 101", Teacher_ID=self.teacher, location="Room 101"
        )
        self.student = Student.objects.create(
            Student_ID="stu123", Student_Name="John", Student_pass="pass"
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
            "old_pass": "pass", "new_pass": "newpass"
        })
        self.assertIn(response.status_code, [200, 302])

    def test_my_enrolled_courses_view(self):
        response = self.client.get(reverse("my_courses"))
        self.assertEqual(response.status_code, 200)

class AssignmentFlowTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.teacher = Teacher_login_informa.objects.create(
            Teacher_ID="T200", Teacher_Name="Prof. Smith", Teacher_pass="teachpass"
        )
        self.course = Student_courses_with_Teacher_name.objects.create(
            course="Science", Teacher_ID=self.teacher, location="Lab 1"
        )
        self.student = Student.objects.create(
            Student_ID="S200", Student_Name="Alice", Student_pass="studentpass"
        )

    
    def test_student_submit_assignment(self):
        session = self.client.session
        session["Stu_id"] = self.student.Student_ID
        session["Stu_name"] = self.student.Student_Name
        session.save()
        test_file = SimpleUploadedFile("assignment.pdf", b"test content", content_type="application/pdf")
        response = self.client.post(reverse("submit_assignment_student"), {
            "ass_name_stu_submit1": "Assignment 1",
            "cor_name_stu_submit1": self.course.course,
            "stu_id_stu_submit1": self.student.Student_ID,
            "attachment_ass_sub": test_file
        })
        self.assertIn(response.status_code, [200, 302])

class CourseSeatsRemainingTest(TestCase):
    def setUp(self):
        self.teacher = Teacher_login_informa.objects.create(
            Teacher_ID="T001", Teacher_Name="Prof. Alpha", Teacher_pass="alpha123"
        )
        self.course = Student_courses_with_Teacher_name.objects.create(
            course="Biology", Teacher_ID=self.teacher, location="Lab 3"
        )

    def test_seats_remaining(self):
        self.assertEqual(self.course.seats_remaining(), 30)  # assuming no students enrolled

class TeacherAssignmentUploadTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.teacher = Teacher_login_informa.objects.create(
            Teacher_ID="T100", Teacher_Name="Dr. Smith", Teacher_pass="password123"
        )
        self.course = Student_courses_with_Teacher_name.objects.create(
            course="Math", Teacher_ID=self.teacher, location="Room 101"
        )
        session = self.client.session
        session["Teacher_id"] = self.teacher.Teacher_ID
        session["Teacher_name"] = self.teacher.Teacher_Name
        session.save()

    def test_teacher_uploads_assignment(self):
        file = SimpleUploadedFile("assignment.pdf", b"dummy content", content_type="application/pdf")
        response = self.client.post(reverse("add_assignment"), {
            "file": file,
            "description": "Chapter 2 assignment"
        })
        self.assertIn(response.status_code, [200, 302])
class CommunicationTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.teacher = Teacher_login_informa.objects.create(
            Teacher_ID="T300", Teacher_Name="Mr. Brown", Teacher_pass="teachpass"
        )
        self.course = Student_courses_with_Teacher_name.objects.create(
            course="History", Teacher_ID=self.teacher, location="Room 12"
        )
        self.student = Student.objects.create(
            Student_ID="S300", Student_Name="Eva", Student_pass="studentpass"
        )
        session = self.client.session
        session["Stu_id"] = self.student.Student_ID
        session["Stu_name"] = self.student.Student_Name
        session["Teacher_id"] = self.teacher.Teacher_ID
        session["Teacher_name"] = self.teacher.Teacher_Name
        session.save()

        self.assignment = Teacher_Assignment_upload_File.objects.create(
            Assignment_name="WW2 Essay",
            course=self.course.course,
            title="Essay on WW2",
            Details="Describe the causes of World War 2",
            attachment="essay.pdf",
            resource="Book",
            Out_Of_Grade="100"
        )

    def test_student_posts_comment(self):
        response = self.client.post(reverse("postComments"), {
            "comment_ass": "Interesting topic!",
            "comment_username": self.student.Student_Name,
            "ass_id": self.assignment.id,
            "serial_no": ""
        })
        self.assertIn(response.status_code, [200, 302])

    def test_student_replies_to_comment(self):
        parent_comment = Assignment_Comments.objects.create(
            comment="Great submission!",
            user=self.teacher.Teacher_Name,
            post=self.assignment.Assignment_name,
            postID=str(self.assignment.id)
        )
        response = self.client.post(reverse("postComments"), {
            "comment_ass": "Thank you!",
            "comment_username": self.student.Student_Name,
            "ass_id": self.assignment.id,
            "serial_no": parent_comment.serial_no
        })
        self.assertIn(response.status_code, [200, 302])
class AdminLoginTest(TestCase):
    def setUp(self):
        self.client = Client()

    def test_admin_login_invalid(self):
        response = self.client.post(reverse("login"), {
            "log_ID": "admin123",
            "log_password": "wrongpass"
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "User ID is incorrect")

    def test_admin_login_missing_fields(self):
        response = self.client.post(reverse("login"), {
            "log_ID": "",
            "log_password": ""
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "User ID is incorrect")
class TeacherAccountCreationTest(TestCase):
    def setUp(self):
        self.client = Client()

    def test_create_teacher_account(self):
        teacher = Teacher_login_informa.objects.create(
            Teacher_ID="T999",
            Teacher_Name="Ms. Clara",
            Teacher_pass="teachsecure"
        )
        self.assertEqual(Teacher_login_informa.objects.count(), 1)
        self.assertEqual(teacher.Teacher_Name, "Ms. Clara")
