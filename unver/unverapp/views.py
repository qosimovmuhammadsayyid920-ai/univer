from django.shortcuts import get_object_or_404, render, redirect
from .models import Course, Student
from django.http import HttpRequest
from .forms import CourseForm, StudentForm
from django.contrib.auth.models import User

def home(request: HttpRequest):
    courses = Course.objects.all()
    students = Student.objects.all()

    context = {
        'courses': courses,
        'students': students,
        'user': User.objects.all().count()
    }
    return render(request, 'unverapp/home.html', context)

def student_by_category(request: HttpRequest, course_id):
    course = get_object_or_404(Course, id=course_id)
    student = Student.objects.filter(courses=course)

    context = { 
        'courses': course,
        'student': student
    }
    return render(request, 'unverapp/student_by_category.html', context)

def student_detail(request: HttpRequest, student_id: int):
    student = get_object_or_404(Student, id=student_id)

    context = {
        'stundet': student
    }
    return render(request, 'unverapp/stundent_detail.html', context)

def create_course(request: HttpRequest):
    if request.user.is_staff:
        if request.method == "POST":
            form = CourseForm(data=request.POST)
            if form.is_valid():
                course = form.save()
                return redirect('student_by_category', course_id=course.id)
        else:
            form = CourseForm()
        context = {
            "form": form
        }
        return render(request, 'unverapp/create_course.html', context)
    return redirect('home')

def create_student(request: HttpRequest):
        if request.method == "POST":
            form = StudentForm(data=request.POST, files=request.FILES)
            if form.is_valid():
                student = form.save(commit=False)
                student.user = request.user
                student.save()
                return redirect('student_detail', student_id=student.id)
        else:
            form = StudentForm()
        context = {
            "form": form
        }
        return render(request, 'unverapp/create_student.html', context)

def update_student(request: HttpRequest, student_id: int):
    if request.user.is_staff:
        student = Student.objects.get(id=student_id)
        if request.method == "POST":
            form = StudentForm(data=request.POST, files=request.FILES, instance=student)
            if form.is_valid():
                student = form.save(commit=False)
                student.user = request.user
                student.save()
                return redirect('student_detail', student_id=student_id)
        else:
            form = StudentForm(instance=student)
        context = {
            "form": form
        }
        return render(request, 'unverapp/update_student.html', context)
    return redirect('home')

def update_course(request: HttpRequest, course_id: int):
    if request.user.is_staff:
        course = Course.objects.get(id=course_id)
        if request.method == "POST":
            form = CourseForm(data=request.POST, files=request.FILES, instance=course)
            if form.is_valid():
                form.save()
                return redirect('student_by_category', course_id=course_id)
        else:
            form = CourseForm(instance=course)
        context = {
            'form': form
        }
        return render(request, 'unverapp/course_update.html', context)
    return redirect('home') 