from django.urls import path
from .views import *
urlpatterns = [
    path('home/', homePage, name='home'),
    path('', loginPage, name='login'),
    path('signup/', signupPage, name='signup'),
    path('logout/', logoutPage, name='logout'),
    path('changepass/', Changepassword, name='changepass'),


    path('category/', categoryPage, name='category'),
    path('addcategory/', addcategoryPage, name='addcategory'),
    path('editcategory/<int:id>/', editcategoryPage, name='editcategory'),
    path('deletecategory/<int:id>/', deletecategoryPage, name='deletecategory'),


    path('Course/', coursepage, name='course'),
    path('addcourse/', addcoursepage, name='addcourse'),
    path('editcourse/<int:id>/', editcoursepage, name='editcourse'),
    path('deletecourse/<int:id>/', deletecoursepage, name='deletecourse'),

    path('Enrollment/', EnrollmentPage, name='Enrollment'),
    path('addEnrollment/', addEnrollmentPage, name='addstudent'),
    path('editEnrollment/<int:id>/', editEnrollmentPage, name='editstudent'),
    path('deleteEnrollment/<int:id>/', deleteEnrollmentPage, name='deletestudent'),

    path('review/', reviewPage, name='review'),
    path('addreview/<int:id>/', addreviewPage, name='addreview'),
    path('editreview/<int:id>/', editreviewPage, name='editreview'),
    path('deletereview/<int:id>/', deletereviewPage, name='deletereview'),


    path('instructor/', instructorPage, name='instructor'),
    path('add_instructor/', addinstructorPage, name='add_instructor'),
    path('edit_instructor/<int:id>/', editinstructorPage, name='edit_instructor'),
    path('delete_instructor/<int:id>/', deleteinstructorPage, name='delete_instructor'),


]