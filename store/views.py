from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .forms import RegisterForm, MarkForm
from .models import Marksheet
def home(request):
    return render(request,'home.html')
def register(request):
    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('login')
    return render(request,'register.html',{'form':form})
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request,user)
            if user.is_superuser:
                return redirect('admin_dashboard')
            else:
                return redirect('marksheet')
    return render(request,'login.html')
def user_logout(request):
    logout(request)
    return redirect('home')
def admin_dashboard(request):
    if not request.user.is_superuser:
        return redirect('login')
    users = User.objects.all()
    return render(request,'admin_dashboard.html',{'users':users})
def add_marks(request,id):
    user = User.objects.get(id=id)
    try:
        marks = Marksheet.objects.get(user=user)
    except:
        marks = None
    form = MarkForm(instance=marks)
    if request.method == 'POST':
        form = MarkForm(request.POST,instance=marks)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = user
            obj.save()
            return redirect('admin_dashboard')
    return render(request,'add_marks.html',{'form':form,'user':user})
def delete_user(request,id):
    user = User.objects.get(id=id)
    user.delete()
    return redirect('admin_dashboard')
def marksheet(request):
    marks = Marksheet.objects.get(user=request.user)
    return render(request,'marksheet.html',{'marks':marks})