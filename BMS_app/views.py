from django.shortcuts import render
from BMS_app import models 
from .forms import user_form as BMS_forms
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth import authenticate, login,logout 

def sign_up(request):
    if request.method == 'POST':
        form = BMS_forms(request.POST)

        if form.is_valid():
            print("FORM IS VALID")
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            return redirect('login')

    else:
            form=BMS_forms()

    return render(request,'sign_up.html',{'form':form})

def login_view(request):
     
    if request.method=='POST':
        username=request.POST.get('username')
        password= request.POST.get('password')

        user=authenticate(request,username=username,password=password)

        if user is not None:
            print(user)
            login(request,user)
            return redirect('dashboard')
        else:
            error_message = "Invalid email or password.please try again."
            return render(request,'login.html',{'error_message':error_message})
               
    return render(request,'login.html')      
               
def dashboard(request):
    return render(request,'dashboard.html')





