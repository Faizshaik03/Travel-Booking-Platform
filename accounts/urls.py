from django.urls import path
from .views import (
    # API Views
    RegisterView, LoginView, LogoutView, ProfileView, ChangePasswordView,
    # Template Views
    register_view, login_view, logout_view, profile_view
)

urlpatterns = [
    # ---------------------------
    # API Routes (JSON responses)
    # ---------------------------
    path('register-api/', RegisterView.as_view(), name='register_api'),
    path('login-api/', LoginView.as_view(), name='login_api'),
    path('logout-api/', LogoutView.as_view(), name='logout_api'),
    path('profile-api/', ProfileView.as_view(), name='profile_api'),
    path('change-password-api/', ChangePasswordView.as_view(), name='change_password_api'),

    # ---------------------------
    # Template Routes (HTML pages)
    # ---------------------------
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('profile/', profile_view, name='profile'),
]
