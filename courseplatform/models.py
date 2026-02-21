from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class AuthUserModel(AbstractUser):
    USER_TYPES=[
        ('Admin','Admin'),
        ('Instructor','Instructor'),
        ('Student','Student'),
    ]
    full_name=models.CharField(max_length=100, null=True)
    user_types=models.CharField(null=True, choices=USER_TYPES) 
    profile_image=models.ImageField(null=True, upload_to="pics")

    def __str__(self):
        return self.username

class InstructorProfile(models.Model):
    name=models.CharField(max_length=100, null=True) 
    experiance=models.CharField(max_length=100, null=True) 
    age=models.IntegerField(null=True) 
    image=models.ImageField(upload_to="Instructor_image", null=True)
    username=models.OneToOneField(AuthUserModel, on_delete=models.CASCADE ,null=True)
    
class CourseCategory(models.Model):
    category_name=models.CharField(max_length=100, null=True)
    description=models.TextField(null=True) 
    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.category_name
    
class CourseModel(models.Model):
    published=[
        ('Yes','Yes'),
        ('No','No'),
    ]
    instructor=models.ForeignKey(AuthUserModel, on_delete=models.CASCADE, null=True)
    category=models.ForeignKey(CourseCategory, on_delete=models.CASCADE, null=True) 
    course_title=models.CharField(max_length=100, null=True)
    course_description=models.TextField(null=True)
    course_thumbnail=models.ImageField(null=True, upload_to="Pics") 
    price=models.IntegerField(null=True)
    is_published=models.CharField(null=True, choices=published)
    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.course_title

class EnrollmentModel(models.Model):
    student=models.ForeignKey(AuthUserModel, on_delete=models.CASCADE, null=True) 
    course=models.ForeignKey(CourseModel, on_delete=models.CASCADE, null=True)
    enrolled_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.student.full_name
    
class ReviewModel(models.Model):
    RATINGS=[
        ('1','1'),
        ('2','2'),
        ('3','3'),
        ('4','4'),
        ('5','5'),
    ]
    student=models.ForeignKey(AuthUserModel, on_delete=models.CASCADE, null=True)
    course=models.ForeignKey(CourseModel, on_delete=models.CASCADE,null=True)
    rating=models.CharField(null=True, choices=RATINGS)
    comment=models.TextField(null=True)
    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.student.full_name