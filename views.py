from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from todo.models import Toodo
from django.contrib.auth import authenticate, login as auth_login


def signup(request):
    if request.method == 'POST':
        fnm = request.POST.get('fnm')
        emailid = request.POST.get('email')
        pwd = request.POST.get('pwd')

        User.objects.create_user(fnm, emailid, pwd)
        return redirect('/login/')

    return render(request, 'signup.html')


def login(request):
    if request.method == 'POST':
        fnm = request.POST.get('fnm')
        pwd = request.POST.get('pwd')

        user = authenticate(request, username=fnm, password=pwd)

        if user is not None:
            auth_login(request, user)
            return redirect('/todo/')

        return redirect('/login/')

    return render(request, 'login.html')


def todo(request):
    if not request.user.is_authenticated:
        return redirect('/login/')

    if request.method == "POST":
        title = request.POST.get('title')

        if title:
            Toodo.objects.create(title=title,user=request.user)
            return redirect('/todo/')

    res = Toodo.objects.filter(user=request.user).order_by('-date')
    return render(request, 'todo.html', {'res': res})

def edit_todo(request, srno):
    if not request.user.is_authenticated:
        return redirect('/login/')

    task = Toodo.objects.get(srno=srno, user=request.user)

    if request.method == "POST":
        title = request.POST.get('title')

        if title:
            task.title = title
            task.save()
            return redirect('/todo/')

    return render(request, 'edit_todo.html', {'task': task})

def delete_todo(request, srno):
    if not request.user.is_authenticated:
        return redirect('/login/')

    if request.method == "POST":
        task = Toodo.objects.get(srno=srno, user=request.user)
        task.delete()

    return redirect('/todo/')
    