from django.urls import path
from .views import login_page, register_page, dashboard_page
from .views import RegisterView
from .views import profile_page
from .views import profile_api

urlpatterns = [
    path('', login_page, name='login'),                     # Serves index.html
    path('register/', register_page, name='register_page'), # Serves register.html
    path('dashboard/', dashboard_page, name='dashboard'),   # Serves dashboard.html
    path('api/register/', RegisterView.as_view(), name='register_api'),  # API endpoint
    path('profile/', profile_page, name='profile'),
    path('api/profile/', profile_api, name='profile_api'),
    path('login/', login_page, name='login'),


]
