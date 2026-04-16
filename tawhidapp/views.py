from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages


# Create your views here.
@login_required
def dashboardPage(req):
    return render(req,'page/dashboard.html')

def registerPage(req):
    if req.method=='POST':
        username=req.POST.get('username')
        email=req.POST.get('email')
        phone=req.POST.get('phone')
        nid=req.POST.get('nid')
        password=req.POST.get('password')
        confirm_password=req.POST.get('confirm_password')


        user_exist = UserModel.objects.filter(username=username).exists()
        email_exist = UserModel.objects.filter(email=email).exists()

        if user_exist and email_exist:
            messages.error(req,"Username already exist")
            return redirect('register')
        else:
            if password==confirm_password:
                UserModel.objects.create_user(
                    username=username,
                    email=email,
                    phone=phone,
                    nid=nid,
                    password=password
                )
                messages.success(req,"Registration successful")
                return redirect('login')
            else:
                messages.error(req,"Password doesn't match")
                return redirect('register')
            

    return render(req,'account/register.html')


def loginPage(req):
    if req.method=='POST':
        username=req.POST.get('username')
        password=req.POST.get('password')

        user=authenticate(req,username=username,password=password)
        if user:
            login(req,user)
            return redirect('dashboard')
        else:
            messages.error(req,"Invalid username or password")
            return redirect('login')
    return render(req,'account/login.html')
        


def logoutPage(req):
    logout(req)
    return redirect('login')
@login_required
def agencyPage(req):
    if req.method=='POST':
        name=req.POST.get('name')
        mobile=req.POST.get('mobile')
        address=req.POST.get('address')
        email=req.POST.get('email')

        AgencyModel.objects.create(
            name=name,
            mobile=mobile,
            address=address,
            email=email
        )

        messages.success(req,"Agency added successfully")
        return redirect('agency')
    data = AgencyModel.objects.all()
    context = {
        'agencys':data
    }

    return render(req,'page/agency.html',context)

@login_required
def servicePage(req):
    if req.method=='POST':
        title=req.POST.get('title')
        duration=req.POST.get('duration')
        price=req.POST.get('price')

        ServiceModel.objects.create(
            title=title,
            duration=duration,
            price=price
        )

        messages.success(req,"Service added successfully")
        return redirect('service')
    data = ServiceModel.objects.all()
    context = {
        'services':data
    }

    return render(req,'page/service.html',context)


@login_required
def agencyEditPage(req,id):
    if req.method=='POST':
        name=req.POST.get('name')
        mobile=req.POST.get('mobile')
        address=req.POST.get('address')
        email=req.POST.get('email')

        AgencyModel.objects.update(
            name=name,
            mobile=mobile,
            address=address,
            email=email
        )

        messages.success(req,"Agency Updated successfully")
        return redirect('agency')
    data = AgencyModel.objects.get(id=id)
    context = {
        'agency':data
    }

    return render(req,'page/agency.html',context)

@login_required
def agencyDeletePage(req,id):
    AgencyModel.objects.filter(id=id).delete()
    messages.success(req,"Agency deleted successfully")
    return redirect('agency')

def serviceEditPage(req,id):
    if req.method=='POST':
        title=req.POST.get('title')
        duration=req.POST.get('duration')
        price=req.POST.get('price')

        ServiceModel.objects.update(
            title=title,
            duration=duration,
            price=price
        )

        messages.success(req,"Service Updated successfully")
        return redirect('service')
    data = ServiceModel.objects.get(id=id)
    context = {
        'service':data
    }

    return render(req,'page/service.html',context)

@login_required
def serviceDeletePage(req,id):
    ServiceModel.objects.filter(id=id).delete()
    messages.success(req,"Service deleted successfully")
    return redirect('service')