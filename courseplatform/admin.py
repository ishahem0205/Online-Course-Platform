from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register([AuthUserModel, CourseCategory, CourseModel, EnrollmentModel, ReviewModel, InstructorProfile])