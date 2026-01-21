from django.http import HttpResponse
from rest_framework import generics
from django.contrib.auth import get_user_model
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .serializers import RegisterSerializer
# Uncomment if you have a LinkedBank model
# from .models import LinkedBank

User = get_user_model()

# Home page
def home(request):
    return HttpResponse("Welcome to Budget Tracker API!")

# Registration API
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

# HTML pages
from django.contrib.auth import authenticate, login
from django.shortcuts import redirect

def login_page(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        user = authenticate(request, email=email, password=password)
        if user:
            login(request, user)
            return redirect("/dashboard/")  # 👈 Redirect to profile instead of dashboard
    return render(request, "index.html")


def register_page(request):
    return render(request, 'register.html')

def dashboard_page(request):
    return render(request, 'dashboard.html')

# ✅ Profile page (HTML)
@login_required
def profile_page(request):
    return render(request, 'profile.html')

# ✅ Profile API (JSON)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile_api(request):
    user = request.user

    # If LinkedBank model exists, fetch linked banks
    # banks = LinkedBank.objects.filter(user=user)
    # linked_banks_data = [
    #     {"bank_name": b.bank_name, "account_number": b.account_number, "verified": b.verified}
    #     for b in banks
    # ]
    linked_banks_data = []  # Placeholder if LinkedBank is not implemented yet

    return Response({
        "full_name": user.full_name,
        "mobile": user.mobile,
        "email": user.email,
        "address": user.address,
        "profile_photo": user.profile_photo.url if user.profile_photo else None,
        "linked_banks": linked_banks_data,
        "last_login": user.last_login,
    })
