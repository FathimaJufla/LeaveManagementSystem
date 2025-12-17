from django.urls import path
from . import views


urlpatterns = [
    path("", views.student_dashboard, name="student_dashboard"),
    path("login/", views.student_login, name="login"),
    path("register/", views.register, name="register"),
]