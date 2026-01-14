
from django.contrib import admin
from django.urls import path
from  myapp.views import*


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',Home,name='home'),
    path('Sign_up/',Sign_up,name='Sign_up'),
    path('Sign_In/',Sign_In,name='Sign_In'),
    path('Log_Out/',Log_Out,name='Log_Out'),
]
