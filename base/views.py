from django.shortcuts import render ,redirect
from django.http import HttpResponse
from base.models import Category ,Articles
from base.form import RegistrationForm
from django import forms
from django.contrib.auth.models import User ,auth
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth .decorators import login_required

# Create your views h


def home(request):
    context={
        'articles':Articles.objects.filter(status='published',is_treanding=True).order_by('-updated_at'),
        'article':Articles.objects.filter(status='published',is_treanding=False).order_by('-updated_at'),
        'draft':Articles.objects.filter(status='draft')
    }
    return render(request,'home.html',context)


def Category_article(request,cat):
    category=Category.objects.get(Category_name=cat)
    context={
        'articles':Articles.objects.filter(Category=category.id).order_by('-updated_at')
    }
    return render(request,'categories.html',context)

@login_required(login_url='login')
def single_article(request,info):
    context={
        'article':Articles.objects.get(slug=info)
    }
    return render(request,'single_article.html',context)


def loginpage(request):
    if request.method=='POST':
        form=AuthenticationForm(request,request.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user=auth.authenticate(username=username,password=password)
            if user is not None:
                auth.login(request,user)
                return redirect('home')
    form=AuthenticationForm()
    return render(request,'login.html',{'form':form})

def register(request):
    if request.method=='POST':
        form=RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        else:
            return render(request,'registration.html',{'form':form})

    form=RegistrationForm()
    return render(request,'registration.html',{'form':form})

def logout(request):
    auth.logout(request)
    return redirect('home')