from django.shortcuts import render,redirect
from .forms import TeacherForm
from .models import Teacher

# Create your views here.
def register(request):
    if request.method == "POST":
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/teacher/login/")
    else:
        form = TeacherForm()
    return render(request,"register.html",{"form":form})



def teacher_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        teacher = Teacher.objects.filter(email=email, password=password).first()
        if teacher:
            user_deatails = Teacher.objects.get(email=email, password=password)
            id = user_deatails.id
            name = user_deatails.name

            request.session['id'] = id
            request.session['name'] = name

            return redirect("teacher_dashboard")
        else:
            return render(request, "login.html", {"error": "Incorrect email or password"})
    return render(request, "login.html")
    

def teacher_dashboard(request):
    name = request.session.get('name', '')
    return render(request, "teacher_dashboard.html", {"name": name})