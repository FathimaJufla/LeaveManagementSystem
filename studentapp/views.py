from django.shortcuts import render,redirect
from .forms import StudentForm
from .models import Student

# Create your views here.
def register(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/student/login/")
    else:
        form = StudentForm()
    return render(request,"register.html",{"form":form})



def student_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        student = Student.objects.filter(email=email, password=password).first()
        if student:
            student_details = Student.objects.get(email=email, password=password)
            id = student_details.id
            name = student_details.name

            request.session['id'] = id
            request.session['name'] = name
            
            return redirect("student_dashboard")
        else:
            return render(request, "login.html", {"error": "Incorrect email or password"})
    return render(request, "login.html")
    

def student_dashboard(request):
    name = request.session.get('name', '')
    return render(request, "student_dashboard.html", {"name": name})
