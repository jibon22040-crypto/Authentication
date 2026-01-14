from django.shortcuts import render,redirect
from .models import Custom_User

from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
# Create your views here.
@login_required
def Home(req):
    return render(req,'home.html')

def Sign_up(req):
    if req.method == "POST":
        full_name = req.POST.get('Name')
        User_Name = req.POST.get('User_Name')
        Email = req.POST.get('Email')
        Password = req.POST.get('Password')
        Confirm_Password = req.POST.get('Confirm_Password')
        
        User_Exists = Custom_User.objects.filter(username=User_Name).exists()
        
        if User_Exists:
            messages.warning(req,"Already exists")
            return redirect('Sign_In')
        
        if Password == Confirm_Password:
            Custom_User.objects.create_user(
                Full_name = full_name,
                username=User_Name,
                email=Email,
                password=Password,    
            )
        else:
            messages.warning(req,"Password not match")
            return redirect('Sign_In')
    return render(req,'signup.html')
    
def Sign_In(req):
    if req.method == "POST":
        Username = req.POST.get('Username')
        Password = req.POST.get('Password')
        
        User=authenticate(req,username=Username,password=Password)
        
        if User:
            login(req,User)
            messages.success(req,"Successfully Login")
            return redirect('home')
        
        else:
            messages.warning(req,"Invalid Login")
            return redirect('Sign_In')
        
    return render(req,'signin.html')
    
def Log_Out(req):
    logout(req)
    return redirect('Sign_In')