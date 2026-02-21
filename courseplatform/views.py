from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from django.contrib import messages
from .models import *
from .forms import *
# Create your views here.

@login_required
def homePage(request):
    return render(request, "home.html")


def signupPage(request):
    if request.method=="POST":
        full_name=request.POST.get('full_name')
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        user_types=request.POST.get('user_types')
        image=request.POST.get('image')

        user_exist=AuthUserModel.objects.filter(username=username).exists()
        if user_exist:
            messages.warning(request, "username already exist")
            return redirect('signup')

        if password==confirm_password:
            AuthUserModel.objects.create_user(
                full_name=full_name,
                username=username,
                email=email,
                password=password,
                user_types=user_types,
                profile_image=image
            )
            return redirect('login')
    return render(request, 'auth/signup.html')

def loginPage(request):

    if request.method=="POST":

        username=request.POST.get('username')
        password=request.POST.get('password')

        user=authenticate(request, username=username, password=password)
       
        if user:
            login(request, user)
            messages.success(request, "user login")
            return redirect('home')
        messages.warning(request, "Invalid credentials")
        return redirect('login')
        
    return render(request, 'auth/login.html')

def logoutPage(request):
    logout(request)
    return redirect('login')

def Changepassword(request):
    current_user=request.user
    if request.method=="POST":
        old_password=request.POST.get('old_password')
        new_password=request.POST.get('new_password')
        confirm_password=request.POST.get('confirm_password')

        if check_password(old_password, current_user.password):
            if new_password==confirm_password:
                current_user.set_password(new_password)
                current_user.save()
                update_session_auth_hash(request, current_user)
                return redirect('home')
    return render(request, 'auth/changepass.html')



#category
@login_required            #first condition
def categoryPage(request):
    if request.user.user_types == "Admin":
        data=CourseCategory.objects.all()
    else:
        messages.warning(request, "Its only for Admin")
        return redirect('home')
    return render(request, 'category/category.html', {'data':data})


@login_required
def addcategoryPage(request):
    cate=CategoryForm()
    if request.method=="POST":
        cate=CategoryForm(request.POST)
        if cate.is_valid():
            cate.save()
            return redirect('category')
    return render(request, 'category/addcategory.html' ,{'cate':cate})
@login_required
def editcategoryPage(request, id):
    data=CourseCategory.objects.get(id=id)
    cate=CategoryForm(instance=data)
    if request.method=="POST":
        cate=CategoryForm(request.POST, instance=data)
        if cate.is_valid():
            cate.save()
            return redirect('category')
    return render(request, 'category/editcategory.html', {'data':data, 'cate':cate})
@login_required
def deletecategoryPage(request, id):
    CourseCategory.objects.get(id=id).delete()
    return redirect('category')


#course
@login_required
def coursepage(request):
    title=request.GET.get('title')
    if title:
        data=CourseModel.objects.filter(course_title__icontains=title)  #left e model name right e get
    else:
        data=CourseModel.objects.all()
    return render(request, 'course/course.html', {'data':data})

@login_required
def addcoursepage(request):
    course=CourseForm()
    if request.method=="POST":
        course=CourseForm(request.POST, request.FILES)
        if course.is_valid():
            course_data=course.save(commit=False)
            course_data.instructor=request.user
            course_data.save()
            return redirect('course')
    return render(request, 'course/addcourse.html', {'course':course})
@login_required
def editcoursepage(request, id):
    data=CourseModel.objects.get(id=id)
    course=CourseForm(instance=data)
    if request.method=="POST":
        course=CourseForm(request.POST, request.FILES,instance=data )
        if course.is_valid():
            course.save()
            return redirect('course')

    return render(request, 'course/editcourse.html', {'data':data, 'course':course})
@login_required
def deletecoursepage(request, id):
    CourseModel.objects.get(id=id).delete()
    return redirect('course')

#Enrollment
@login_required
def EnrollmentPage(request):
    if request.user.user_types == "Student":
        data=EnrollmentModel.objects.filter(student=request.user)
    else:
        data=EnrollmentModel.objects.all()
    return render(request, 'Enrollment/student.html', {'data':data})
@login_required
def addEnrollmentPage(request):
    student=EnrollmentForm()
    if request.method=="POST":
        student=EnrollmentForm(request.POST)
        if student.is_valid():
            student_data=student.save(commit=False)
            student_data.student=request.user
            student_data.save()
            return redirect('Enrollment')

    return render(request, 'Enrollment/addstudent.html', {'student':student})
@login_required
def editEnrollmentPage(request, id):
    data=EnrollmentModel.objects.get(id=id)
    student=EnrollmentForm(instance=data)
    if request.method=="POST":
        student=EnrollmentForm(request.POST,instance=data)
        if student.is_valid():
            student.save()
            return redirect('Enrollment')

    return render(request, 'Enrollment/editstudent.html', {'data':data, 'student':student})
@login_required
def deleteEnrollmentPage(request, id):
    EnrollmentModel.objects.get(id=id).delete()
    return redirect('Enrollment')


#review
def reviewPage(request):
    user=request.user
    if user.user_types == "Student":
        data=ReviewModel.objects.filter(student=user)
    else:
        data=ReviewModel.objects.all()
    return render(request, 'review/review.html', {'data':data})

def addreviewPage(request, id):
    data=CourseModel.objects.get(id=id)
    review=ReviewForm()
    if request.method=="POST":
        review=ReviewForm(request.POST)
        if review.is_valid():
            review_data=review.save(commit=False)
            review_data.course=data
            review_data.student=request.user
            review_data.save()
            return redirect('review')
    return render(request, 'review/addreview.html', {'review':review, 'data':data})

def editreviewPage(request, id):
    data=ReviewModel.objects.all()
    review=ReviewForm(instance=data)
    if request.method=="POST":
        review=ReviewForm(request.POST, instance=data)
        if review.is_valid():
            review.save()
            return redirect('review')

    return render(request, 'review/editreview.html', {'data':data, 'review':review})

def deletereviewPage(request, id):
    ReviewModel.objects.get(id=id).delete()
    return redirect('review')

#instructor profile

def instructorPage(request):
    if request.user.user_types == "Instructor":
        data=InstructorProfile.objects.filter(username=request.user)
    data=InstructorProfile.objects.all()
    return render(request, 'instructor/instructor.html', {'data':data})

def addinstructorPage(request):
    if request.method=="POST":
        name=request.POST.get('name')
        experiance=request.POST.get('experiance')
        age=request.POST.get('age')
        image=request.FILES.get('image')
        username=request.POST.get('username')

        user_exist=AuthUserModel.objects.filter(username=username).exists()
        if user_exist:
            messages.warning(request, "Username Already Exist")
            return redirect('add_instructor')
        user=AuthUserModel.objects.create_user(
            username=username,
            password="12345",
            user_types="Instructor"
        )
        if user:
            InstructorProfile.objects.create(
                username=user,
                name=name,
                experiance=experiance,
                age=age,
                image=image
            )
            messages.success(request,"Instructor Successfully Add")
            return redirect('instructor')
        messages.warning(request, "Username Didnt add")
        return redirect('add_instructor')
    return render(request, 'instructor/addinstructor.html')

def editinstructorPage(request, id):
    data=InstructorProfile.objects.get(id=id)
    if request.method=="POST":
        data.name=request.POST.get('name')
        data.experiance=request.POST.get('experiance')
        data.age=request.POST.get('age')
        image=request.FILES.get('image')
        if image:
            data.image=image           
        data.save()
        return redirect('instructor')
    return render(request, 'instructor/editinstructor.html', {'data':data})

def deleteinstructorPage(request, id):
    InstructorProfile.objects.get(id=id).delete()
    messages.success(request,"Successfully delete")
    return redirect('instructor')
