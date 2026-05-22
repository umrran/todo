from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from todo.todoList import models
from todo.todoList.models import TODOO
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
# Create your views here.
def signup(request):
    if request.method == 'POST':
        username=request.POST.get('username')
        email=request.POST.get('email')
        password =request.POST.get('password')
        my_user=User.objects.create_user(username,email,password)
        my_user.save()
        return redirect('/login')
        
       
    return render(request, 'signup.html')


def login_view(request):
    if request.method=='POST':
         username=request.POST.get('username')
         password=request.POST.get('password')
         userr=authenticate(request, username=username, password=password)
         if userr is not None:
             login(request, userr)
             return redirect('/todo')
         else:
             return redirect('/login')
        
    return render(request, 'login.html')
    
@login_required(login_url='/login')
def todo(request):
    if request.method=='POST':
        title=request.POST.get('title')
        print(title)
        obj =models.TODOO(title=title,user=request.user)
        obj.save()
        user = request.user
        res = models.TODOO.objects.filter(user=request.user).order_by('-date')
        return redirect('/todo', {':res':res})
    res = models.TODOO.objects.filter(user=request.user).order_by('-date')
    return render(request, 'todo.html', {'res':res})

@login_required(login_url='/login')    
def edit_todo(request, srno):
    if request.method=='POST':
        title=request.POST.get('title')
        print(title)
        obj =models.TODOO.objects.get(srno=srno)
        obj.title = title
        obj.save()
        user = request.user
        return redirect('/todo', {':obj':obj})
    obj =models.TODOO.objects.get(srno=srno)
  
    return render(request, 'edit_todo.html')
    
@login_required(login_url='/login')
def delete_todo(request, srno):
    obj =models.TODOO.objects.get(srno=srno)
    obj.delete()
    return redirect('/todo')

def signout(request):
    logout(request)
    return redirect('/login')