from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login

def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request,user)

            if user.user_type == 1:
                return redirect("admin_dashboard")

            elif user.user_type == 2:
                return redirect("teacher_dashboard")

            else:
                return redirect("student_dashboard")

    return render(
        request,
        "accounts/login.html"
    )
from django.contrib.auth.decorators import login_required

@login_required
def admin_dashboard(request):
    return render(
        request,
        "dashboard/admin_dashboard.html"
    )

@login_required
def teacher_dashboard(request):
    return render(
        request,
        "dashboard/teacher_dashboard.html"
    )

@login_required
def student_dashboard(request):
    return render(
        request,
        "dashboard/student_dashboard.html"
    )
@login_required
def student_dashboard(request):
    return render(
        request,
        'dashboard/student_dashboard.html'
    )