from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Teacher_login_informa, Student, store_email_teach_new, store_email_stu_new, Student_courses_with_Teacher_name, Grade_Student, Teacher_Assignment_upload_File, Student_Submit_Assignment_pro, Assignment_Comments
from django.contrib.auth.models import User
from .models import Course, Enrollment
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password, make_password
from django.contrib.auth import authenticate, login, logout
from .forms import chg_pass, chg_pass_stu
from django.core.files.storage import FileSystemStorage
from .templatetags import get_dict
from django.http import JsonResponse




def index(request):

    return render(request, 'index.html')


def login_func(request):
    if request.method == 'POST':
        log_ID = request.POST['log_ID']
        log_password = request.POST['log_password']

        stu_matching= Student.matching_loging_stu(log_ID)
        teacher_matching= Teacher_login_informa.matching_loging_teacher(log_ID)

        if stu_matching:

            if stu_matching.Student_pass == log_password:
                request.session['Stu_id'] = stu_matching.Student_ID
                request.session['Stu_name'] = stu_matching.Student_Name

                return redirect('index')

            else:
                messages.error(request, "Password is incorrect")
                return render(request, 'login.html')

        elif teacher_matching:
            if teacher_matching.Teacher_pass == log_password:
                request.session['Teacher_id'] = teacher_matching.Teacher_ID
                request.session['Teacher_name'] = teacher_matching.Teacher_Name
                request.session['Teacher_pass'] = teacher_matching.Teacher_pass

                return redirect('index')

            else:
                messages.error(request, "Password is incorrect")
                return render(request, 'login.html')

        else:
            messages.error(request, "User ID is incorrect")
            return render(request, 'login.html')

    else:
        return render(request, 'login.html')


def profile(request):
    if request.method == "POST":
        get_id_show= request.POST.get('get_id_show')


        check_user_id = store_email_teach_new.matching_show_teacher(get_id_show)
        check_user_id_stu = store_email_stu_new.matching_show_stu(get_id_show)

        if check_user_id:
            profile_email = check_user_id.Teacher_email
            d1 = {'profile_email': profile_email}
            return render(request, 'profile.html', d1)

        elif check_user_id_stu:
            profile_email = check_user_id_stu.Student_email
            d1 = {'profile_email': profile_email}
            return render(request, 'profile.html', d1)

        else:

            no_email="No Email Added !! Go to Settings to add email or click here."
            d2 = {'no_email': no_email}
            return render(request, 'profile.html', d2)
    else:
        return render(request, 'profile.html')


def settings(request):
    if request.method == "POST":
        # get some values
        add_email_user_id = request.POST.get('add_email_user_id')
        add_email_user_pass = request.POST.get('add_email_user_pass')
        add_email_user_email = request.POST.get('add_email_user_email')

        # get login userID
        user_id_uniq = request.POST.get('user_id_uniq')

        # if main password and given passwords are same
        if user_id_uniq==add_email_user_id:
            # chech if already added a email
            check_email = store_email_teach_new.matching_show_teacher(add_email_user_id)

            check_email_stu = store_email_stu_new.matching_show_stu(add_email_user_id)

            if check_email:
                messages.error(request, "Oh !! You Already Added your Email !! No need to add email. Go to your Profile. ")
                return redirect('settings')

            elif check_email_stu:
                messages.error(request,"Oh !! You Already Added your Email !! No need to add email. Go to your Profile. ")
                return redirect('settings')

            else:
                # matching user id to login informations
                teacher_matching_add_email = Teacher_login_informa.matching_loging_teacher(add_email_user_id)
                stu_matching_ID = Student.matching_loging_stu(add_email_user_id)

                if teacher_matching_add_email:
                    # matching email to login info
                    if teacher_matching_add_email.Teacher_pass == add_email_user_pass:

                        storing_email_teach = store_email_teach_new(Teacher_ID=add_email_user_id,
                                                                    Teacher_email=add_email_user_email)
                        storing_email_teach.save()
                        messages.success(request, "Weldone, Your Email has been successfully added to your profile !!")
                        return redirect('settings')

                    else:
                        messages.error(request, "Password is incorrect")
                        return render(request, 'settings.html')

                elif stu_matching_ID:
                    if stu_matching_ID.Student_pass == add_email_user_pass:

                        storing_email_stud = store_email_stu_new(Student_ID=add_email_user_id,
                                                                    Student_email=add_email_user_email)
                        storing_email_stud.save()
                        messages.success(request, "Weldone, Your Email has been successfully added to your profile !!")
                        return redirect('settings')

                    else:
                        messages.error(request, "Password is incorrect")
                        return render(request, 'settings.html')

                else:
                    messages.error(request, "Your User ID is Invalid !! ")
                    return render(request, 'settings.html')

        else:
            messages.error(request, "This is not Your ID !! ")
            return render(request, 'settings.html')

    else:
        return render(request, 'settings.html')


def check_user(request):
    if request.method=="POST":
        get_id_teach= request.POST.get('get_id_teach')
        context = {'get_id_teach':get_id_teach}
        return render(request, 'check_user.html', context)
    else:
        return redirect('/')


def check_user_password(request):
    if request.method=="POST":
        check_id=request.POST.get('check_id')
        check_pass=request.POST.get('check_pass')

        get_id_teacher=request.POST.get('get_id_teacher')
        # get_id_student=request.POST.get('get_id_student')


        get_pass_teach = Teacher_login_informa.objects.get(Teacher_ID=get_id_teacher)
        teacher_pass_match = get_pass_teach.Teacher_pass

        if get_id_teacher==check_id:
            if check_pass==teacher_pass_match:
                return render(request, 'change_pass.html')
            else:
                messages.error(request, "Your Password is Incorrect !!")
                return redirect('/')

        else:
            messages.error(request, "It is not Your User ID or Valid User ID !!")
            return redirect('/')

    else:
        return redirect('/')


def check_user_password_student(request):
    if request.method=="POST":
        check_id=request.POST.get('check_id')
        check_pass=request.POST.get('check_pass')

        get_id_student=request.POST.get('get_id_student')
        print(check_id, check_pass, get_id_student)

        get_pass_stu = Student.objects.get(Student_ID=get_id_student)
        teacher_pass_match = get_pass_stu.Student_pass

        if get_id_student==check_id:
            if check_pass==teacher_pass_match:
                return render(request, 'change_pass_student.html')
            else:
                messages.error(request, "Your Password is Incorrect !!")
                return redirect('/')

        else:
            messages.error(request, "It is not Your User ID or Valid User ID !!")
            return redirect('/')

    else:
        return redirect('/')


def check_user_student(request):
    if request.method=="POST":
        get_id_stu= request.POST.get('get_id_stu')
        print(get_id_stu)
        context = {'get_id_stu':get_id_stu}
        return render(request, 'check_user_stu.html', context)
    else:
        return redirect('/')



def update_change_password(request, pk):
    teach = Teacher_login_informa.objects.get(Teacher_ID=pk)

    form = chg_pass(instance=teach)

    if request.method == 'POST':
        form = chg_pass(request.POST, instance=teach)
        if form.is_valid():
            form.save()
            return redirect('/')
    context = {'form':form}
    return render(request, 'change_password.html', context)


def update_change_password_stu(request, pk):
    stu_pas_ch = Student.objects.get(Student_ID=pk)

    form = chg_pass_stu(instance=stu_pas_ch)

    if request.method == 'POST':
        form = chg_pass_stu(request.POST, instance=stu_pas_ch)
        if form.is_valid():
            form.save()
            return redirect('/')
    context = {'form':form}
    return render(request, 'change_password.html', context)


def stu_course(request):
    if request.method == "POST":
        stu_course_id=request.POST.get('stu_course_id')
        get_course_name = Student.objects.get(Student_ID=stu_course_id)
        get_course_name_id = get_course_name.id
        get_student_name = get_course_name.Student_Name
        get_student_course = get_course_name.course
        # print(get_student_course)

       
        stu_id_page_username = get_course_name.course
        # print(stu_id_page_username)

        teacher_id_course = Student_courses_with_Teacher_name.objects.get(course=stu_id_page_username)
        # print(teacher_id_course.Teacher_ID)
        # print(teacher_id_course.id)

        get_id_course_stud = teacher_id_course.id

        teacher_ns_interface = teacher_id_course.Teacher_ID

        teacher_name_course = Teacher_login_informa.objects.get(Teacher_ID=teacher_ns_interface)
        # print(teacher_name_course.Teacher_Name)

        teacher_ns_interface12 = teacher_name_course.Teacher_Name

        repDict = {}
        for reply in replies:
            if reply.parent.serial_no not in repDict.keys():
                repDict[reply.parent.serial_no] = [reply]

            else:
                repDict[reply.parent.serial_no].append(reply)

        context = {'stu_id_page_username':stu_id_page_username, 'teacher_ns_interface': teacher_ns_interface12, 'get_assignmet_for_stu': get_assignmet_for_stu, 'get_submit_assignment_stu': get_submit_assignment_stu, 'get_grade_of_my_grade':get_grade_of_my_grade, 'stu_course_id':stu_course_id, 'get_student_name':get_student_name, 'get_all_comments':get_all_comments, 'get_assignment12':get_assignment12, 'repDict':repDict}

        return render(request, 'stu_course.html', context)

    else:
        return redirect('/')


def sir_course(request):
    if request.method == "POST":
        teach_course_id=request.POST.get('teach_course_id')
        # print(teach_course_id)

        get_id_teach = Teacher_login_informa.objects.get(Teacher_ID=teach_course_id)
        # print(get_id_teach.id)

        get_id_teach_id = get_id_teach.id

        get_course_name_th = Student_courses_with_Teacher_name.objects.filter(Teacher_ID=get_id_teach_id)
        # print(get_course_name_th)

        context1 = {'get_course_name_t_cours':get_course_name_th}

        return render(request, 'teacher_page.html', context1)

    else:
        return redirect('/')
        
def stu_id_details(request):
    if request.method=="POST":
        get_id_stu_details = request.POST.get('get_id_stu_details')
        print(get_id_stu_details)

        get_details_stu = Student.objects.get(Student_ID=get_id_stu_details)
        print(get_details_stu)

        context3= {'get_details_stu':get_details_stu}

        return render(request, 'stu_id_details.html', context3)

    else:
        return redirect('/')
#@login_required
def available_courses(request):
    student_id = request.session.get("Stu_id")
    if not student_id:
        # not logged in
        return redirect('login')
    student = get_object_or_404(Student, Student_ID=student_id)
    enrolled_courses = Enrollment.objects.filter(student=student).values_list('course_id', flat=True)
    courses = Course.objects.exclude(id__in=enrolled_courses)
    print("Student ID:", student_id)
    print("Enrolled course IDs:", list(enrolled_courses))
    print("Available courses:", list(courses))
    return render(request, 'available_courses.html', {'courses': courses})


#@login_required
def enroll_course(request, course_id):
    student_id = request.session.get("Stu_id")
    if not student_id:
        # not logged in
        return redirect('login')
    student = get_object_or_404(Student, Student_ID=student_id)
    course = Course.objects.get(id=course_id)
    if course.seats_remaining() > 0:
        Enrollment.objects.get_or_create(student=student, course=course)
        messages.success(request, "Enrollment successful!")
    else:
        messages.error(request, "This course is full.")
    return redirect('available_courses')
#@login_required
def my_enrolled_courses(request):
    student_id = request.session.get("Stu_id")
    if not student_id:
        # not logged in
        return redirect('login')
    student = get_object_or_404(Student, Student_ID=student_id)
    enrollments = Enrollment.objects.filter(student=student).select_related('course')
    return render(request, 'my_courses.html', {'enrollments': enrollments})
#@login_required
def course_seat_count(request, course_id):
    course = Course.objects.get(id=course_id)
    return JsonResponse({'seats_remaining': course.seats_remaining()})


def logout_func(request):
    request.session.clear()
    return redirect('login')


