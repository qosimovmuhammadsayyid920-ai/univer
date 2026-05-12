from django.shortcuts import get_object_or_404, render, redirect
from .models import Course, Student
from django.http import HttpRequest
from .forms import CourseForm, StudentForm

def home(request: HttpRequest):
    courses = Course.objects.all()
    students = Student.objects.all()

    context = {
        'courses': courses,
        'students': students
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
    if request.user.is_staff:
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
    return redirect('home')
