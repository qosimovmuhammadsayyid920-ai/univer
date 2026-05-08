from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('course/<int:course_id>/', views.student_by_category, name='student_by_category'),
    path('student/<int:student_id>/', views.student_detail, name='student_detail')
]