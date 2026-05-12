from django import forms
from .models import Course, Student

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = "__all__"

        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control"
            }),
            "description": forms.TextInput(attrs={
                "class": "form-control"
            }),
            "price": forms.NumberInput(attrs={
                "class": "form-control"
            }),
            "duration": forms.NumberInput({
                "class": "form-control"
            }),
            "is_active": forms.CheckboxInput(attrs={
                "class": "form-control"
            })
        }

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student 
        exclude = ("user", )

        widgets = {
            "phone": forms.TextInput(attrs={
                "class": "form-control"
            }),
            "age": forms.NumberInput(attrs={
                "class": "form-control"
            }),
            "address": forms.TextInput(attrs={
                "class": "form-control"
            }),
        }

