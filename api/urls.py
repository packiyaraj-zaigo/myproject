from django.urls import path
from .views import create_user
from .views import login_user



urlpatterns = [
    path('create-user/', create_user),
    path('login/', login_user),
]
