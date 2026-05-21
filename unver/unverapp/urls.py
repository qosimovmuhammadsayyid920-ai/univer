from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('course/create/', views.create_course, name='create_course'),
    path('course/<int:course_id>/', views.student_by_category, name='student_by_category'),
    path('student/create/', views.create_student, name="create_student"),
    path('student/<int:student_id>/', views.student_detail, name='student_detail'),
    path('student/update/<int:student_id>', views.update_student, name='update_student'),
    path('student/<int:student_id>/', views.delete_student, name='delete_stundet'),
    path('course/update/<int:course_id>/', views.update_course, name='update_course'),
    path('course/<int:course_id>/delete/', views.delete_course, name='delete_course')
]