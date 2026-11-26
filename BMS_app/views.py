from django.shortcuts import render
from BMS_app import models 
from .forms import user_form as BMS_forms
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth import authenticate, login,logout

def sign_up(request):
    if request.method == 'POST':
        form = BMS_forms(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            return redirect('login')

    else:
            form=BMS_forms()

    return render(request,'sign_up.html',{'form':form})

def login(request):
     
     if request.method=='POST':
          email=request.POST.get('email')
          password= request.POST.get('password')

          user=authenticate(request,email=email,password=password)

          if user is not None:
               
               
          






