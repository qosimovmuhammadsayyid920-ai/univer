from django.shortcuts import get_object_or_404, render
from .models import Course, Student
from django.http import HttpRequest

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
