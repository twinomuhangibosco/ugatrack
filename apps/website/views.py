from django.shortcuts import render
from django.views.decorators.http import require_safe


@require_safe
def home(request):
    return render(request, "website/home.html")


@require_safe
def user_login(request):
    return render(request, "website/login.html")


@require_safe
def staff_login(request):
    return render(request, "website/staff_login.html")
