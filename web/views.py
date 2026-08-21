from django.shortcuts import render,redirect
from web.forms import EmployeeForm
from .models import Employee
from . import models
from .utils import send_email_client

def send_email(request):
    send_email_client()
    return redirect("/show")

def index(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                return redirect('/show')
            except:
                pass
    else:
        form = EmployeeForm()
    return render(request,'index.html',{'employee': form})


def show(request):
    emp = Employee.objects.all()
    return render(request,"show.html",{'chacha':emp})

def delete(request,id):
    employee = Employee.objects.get(id=id)
    employee.delete()
    return redirect('/show')


def edit(request,id):
    employee = Employee.objects.get(id=id)
    return render(request,'edit.html',{'chacha':employee})

def update(request,id):
    employee = Employee.objects.get(id=id)
    form = EmployeeForm(request.POST, instance=employee)
    if form.is_valid():
        form.save()
        return redirect('/show')
    return render(request,'edit.html',{'employee':employee})


def search(request):
    if request.method == "POST":
        id = request.POST.get('ID')
        

    emp = Employee.objects.filter(id=id)
    return render(request,"show.html",{'chacha':emp})


def login(request):
    if request.method == 'POST':
        ename = request.POST.get('ename')
        password = request.POST.get('password')
        check_user = Employee.objects.filter(ename=ename,password=password)
        if check_user:
            request.session['ename'] = ename
            request.session.set_expiry(60)
            return redirect('/show')
            # res = redirect('/index')
            # res = render(request,'index.html')
            # res.set_cookie('ename', username, max_age=60)
            # res.set_cookie('password', password, max_age=60)
            # return res
        error_name = 'username or password is incorrect'
    return render(request,'login.html',locals())

def about(request):
    return render(request,'about.html')

# def login(request):
#     return render(request,'login.html')

def contact(request):
    return render(request, 'contact.html')
