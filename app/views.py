from django.shortcuts import render, redirect
from .import models
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth import login

# Create your views here.

def home(request):
    assign = models.Assign.objects.all()

    context = {
        "assign":assign,
    }
    return render(request, "index.html", context=context)

def detail(request, article_id):
    article = models.Assign.objects.get(id=article_id)

    context = {
        "article": article
    }
    return render(request, "detail.html", context=context)

def chart(request):
    return render(request, "widget-chart.html")

def data(request):
    data = models.DataVidget.objects.all()

    context = {
        "data":data,
    }
    return render(request, "widget-data.html", context=context)

def chat(request):
    return render(request, "chat.html")

def portfolio(request):

    category = models.AllCategories.objects.all()

    context = {
        "category":category
    }
    
    return render(request, "portfolio.html", context=context)

def blog(request):
    blog = models.BlogPage.objects.all()

    context = {
        "blog":blog
    }
    return render(request, "blog.html", context=context)

def calendar(request):
    return render(request, "calendar.html")

def emailinbox(request):
    return render(request, "email-inbox.html")

def emailcompose(request):
    return render(request, "email-compose.html")

def emailread(request):
    return render(request, "email-read.html")

def basicform(request):
    return render(request, "basic-form.html")

def datatables(request):
    cash = models.Cash.objects.all()

    context = {
        "cash":cash
    }
    return render(request, "datatables.html", context=context)

def chartamchart(request):
    return render(request, "chart-amchart.html")

def chartapexchart(request):
    return render(request, "chart-apexchart.html")

def authlogin(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user_obj = User.objects.get(email=email)
            user = authenticate(request, username=user_obj.username, password=password)
        except User.DoesNotExist:
            user = None
        
        if user:
            login(request, user)
            return redirect('home')
    
    return render(request, "auth-login.html")


def authregister(request):
    if request.method == "POST":
        first_name = request.POST.get('username')
        last_name = request.POST.get('lastname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password2')  # ← XATO! HTMLda 'password_confirm' deb yozilgan

        if password == password_confirm:
            user = User.objects.create_user(
                username=first_name,
                first_name=first_name,
                last_name=last_name,
                email=email,
                password=password
            )
            
            user.is_staff = True
            user.is_superuser = True
            user.save()
            
            login(request, user)
            return redirect('home')

    return render(request, "auth-register.html")

def authforgotpassword(request):

    return render(request, "auth-forgot-password.html")

def authresetpassword(request):
    return render(request, "auth-reset-password.html")