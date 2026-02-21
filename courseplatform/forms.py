from django import forms 
from .models import *

class CategoryForm(forms.ModelForm):
    class Meta:
        model=CourseCategory
        fields='__all__'
        widgets={
            'created_at':forms.DateInput(attrs={'type':'date'})
        }

class CourseForm(forms.ModelForm):
    class Meta:
        model=CourseModel
        fields="__all__"
        widgets={
            'created_at':forms.DateInput(attrs={'type':'date'})
        }
        exclude=[
            'instructor'
        ]

class EnrollmentForm(forms.ModelForm):
    class Meta:
        model=EnrollmentModel
        fields="__all__"
        widgets={
            'enrolled_at':forms.DateInput(attrs={'type':'date'})
        }
        exclude=[
            'student'
        ]

class ReviewForm(forms.ModelForm):
    class Meta:
        model=ReviewModel
        fields="__all__"
        widgets={
            'created_at':forms.DateInput(attrs={'type':'date'})
        }
        exclude=['course', 'student']