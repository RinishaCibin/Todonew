from django.shortcuts import render,redirect
from django.contrib import messages
from django.views import View
from django.contrib.auth.forms import UserCreationForm
from account.forms import UserForm,SigninForm
from account.forms import *
from django.contrib.auth import authenticate,login,logout
# Create your views here.

class HomeView(View):
    def get(self,request):
        return render(request,"index.html")
    
class UserSignUpView(View):
    def get(self,request):
        # form = UserCreationForm()
        form = UserForm()
        return render(request,"signup.html",{"form":form})
    def post(self,request):
        form_data = UserForm(data=request.POST)
        print(form_data)
        if form_data.is_valid():
            form_data.save()
            messages.success(request,"SignUp Sucessfull ")
            return redirect('home')
        # messages.warning(request,"Error,Please Signup again !")
        return render(request,"signup.html",{"form":form_data})
    
class UserSignInView(View):
    def get(self,request):
        form = SigninForm()
        return render(request,"log.html",{"form":form})
    def post(self,request):
        form_data = SigninForm(data=request.POST)
        if form_data.is_valid():
            uname = form_data.cleaned_data.get('username')
            pswd = form_data.cleaned_data.get('password')
            user=authenticate(request,username=uname,password=pswd)
            if user:
                login(request,user)
                messages.success(request,"Signin Successfull!!")
                return redirect('dashb')
            else:
                messages.warning(request,"Invalid Username/Password")
                return redirect('signin')
        return render(request,"log.html",{"form":form_data})

class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect('home')
        
