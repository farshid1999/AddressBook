from django.contrib.auth import login, logout
from django.contrib.auth.hashers import check_password
from django.shortcuts import render, redirect
from p_contacts.models import City, Country
from django.http import JsonResponse
from .forms import *
from media.tasks.layerdmap import LayeredStringMap


# Create your views here.
from p_users.models import User


def logout_view(request):
    logout(request)
    return redirect('login')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            return JsonResponse({"success": False, "message": "Invalid Password or Username"}, status=400)

        if not check_password(password, user.password):
            return JsonResponse({"success": False, "message": "Invalid Password or Username"}, status=400)


        login(request,user)
        return redirect('contacts')

    return render(request,'p_users/login.html')

def user_panel_view(request):
    return render(request,'p_users/panel.html',{'form':UserProfileForm})

def register_view(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            return JsonResponse({"success": False, "message": "Passwords do not match"}, status=400)

        if User.objects.filter(username=username).exists():
            return JsonResponse({"success": False, "message": "Username already exists"}, status=400)

        if User.objects.filter(email=email).exists():
            return JsonResponse({"success": False, "message": "Email already registered"}, status=400)

        user = User.objects.create_user(
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name,
            password=password,
            phone=phone
        )
        user.save()
        return JsonResponse({"success": True, "redirect_url": "/"})

    return render(request, "p_users/register.html")


def panel_view(request):
    return render(request, 'p_users/panel.html')


def show_country(request):
    if request.method == 'POST':
        c = request.POST.get('country', '')
        countries = Country.objects.filter(name__icontains=c).values_list('name', flat=True)
        return JsonResponse({
            'countries': list(countries)
        })
    return JsonResponse({'error': 'Invalid request'}, status=400)


def show_city(request):
    if request.method == 'POST':
        c = request.POST.get('city', '')
        cities = City.objects.filter(name__icontains=c).values_list('name', flat=True).distinct()
        return JsonResponse({
            'cities': list(cities)
        })
    return JsonResponse({'error': 'Invalid request'}, status=400)
