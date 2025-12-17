from django.urls import path
from . import views


urlpatterns = [
    path("login/", views.teacher_login, name="login"),
    path("register/", views.register, name="register"),
    path("", views.teacher_dashboard, name="teacher_dashboard"),
]