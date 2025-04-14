from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone

# Create your models here.

class Teacher_login_informa(models.Model):
    Teacher_ID = models.CharField(max_length=50)
    Teacher_Name = models.CharField(max_length=255)
    Teacher_pass = models.CharField(max_length=255)
    class Meta:
        verbose_name = "Teacher Information"
        verbose_name_plural = "Teachers Information"
    def __str__(self):
        return self.Teacher_ID

    @staticmethod
    def matching_loging_teacher(userID):
        try:
            return Teacher_login_informa.objects.get(Teacher_ID=userID)
        except:
            return False
class store_email_teach_new(models.Model):
    Teacher_ID = models.CharField(max_length=100)
    Teacher_email = models.CharField(max_length=30)
    class Meta:
        verbose_name = "Teacher Email"
        verbose_name_plural = "All Teacher Emails"
    def __str__(self):
        return self.Teacher_ID

    @staticmethod
    def matching_show_teacher(userID):
        try:
            return store_email_teach_new.objects.get(Teacher_ID=userID)
        except:
            return False


class Student_courses_with_Teacher_name(models.Model):
    course = models.CharField(max_length=200)
    Teacher_ID = models.ForeignKey(Teacher_login_informa, on_delete=models.CASCADE)
    class Meta:
        verbose_name = "Course"
        verbose_name_plural = "All Courses"
    def __str__(self):
        return self.course


class Student(models.Model):
    Student_ID = models.CharField(max_length=225, unique=True)
    Student_Name = models.CharField(max_length=255)
    course = models.ForeignKey(Student_courses_with_Teacher_name, on_delete=models.CASCADE)
    Student_pass = models.CharField(max_length=255)
    class Meta:
        verbose_name = "Student Information"
        verbose_name_plural = "Students Information"
    def __str__(self):
        return self.Student_ID

    @staticmethod
    def matching_loging_stu(userID):
        try:
            return Student.objects.get(Student_ID=userID)
        except:
            return False


class store_email_stu_new(models.Model):
    Student_ID = models.CharField(max_length=100)
    Student_email = models.CharField(max_length=30)
    class Meta:
        verbose_name = "Student Email"
        verbose_name_plural = "All Student Emails"
    def __str__(self):
        return self.Student_ID

    @staticmethod
    def matching_show_stu(userID):
        try:
            return store_email_stu_new.objects.get(Student_ID=userID)
        except:
            return False


class Instructor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.CharField(max_length=100)

    def __str__(self):
        return self.user.get_full_name()

class Course(models.Model):
    course = models.CharField(max_length=200)
    instructor = models.CharField(max_length=100, blank=True, null=True)
    schedule = models.CharField(max_length=100, blank=True, null=True)  # e.g., "Mon & Wed 10-11 AM"
    location = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.course

    def seats_remaining(self):
        max_seats = 30
        current_enrollments = self.students.count()  # use the related_name from Enrollment
        return max_seats - current_enrollments


    

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, related_name='students', on_delete=models.CASCADE)
    date_enrolled = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ('student', 'course')
# Create your models here.
