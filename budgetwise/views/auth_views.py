from django.contrib.auth import logout, authenticate, login
from django.shortcuts import render,  redirect
from ..models import User


def login_view(request):
    if request.user.is_authenticated:
        return redirect("budgetwise:index")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("budgetwise:index")
        else:
            return render(request, "budgetwise/auth/login.html", {
                "error": "Incorrect Credentials!",
                "username": username
            })

    return render(request, "budgetwise/auth/login.html")


def register_view(request):
    if request.user.is_authenticated:
        return redirect("budgetwise:index")

    if request.method == "POST":
        full_name = request.POST.get("full_name", "").strip()
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")
        username_error = ""
        if not username:
            username_error = "Username is Required"
        elif User.objects.filter(username=username).exists():
            username_error = "Username already exists."

        password_error = ""
        if not password:
            password_error = "Password is Required"

        confirm_password_error = ""
        if confirm_password != password:
            confirm_password_error = "Confirm Password Must Match with Password"

        if username_error or password_error or confirm_password_error:
            return render(request, "budgetwise/auth/register.html", {
                "username": username,
                "full_name": full_name,
                "username_error": username_error,
                "password_error": password_error,
                "confirm_password_error": confirm_password_error,
            })

        try:
            user = User.objects.create_user(
                username=username, password=password, full_name=full_name)
            user.save()

        except Exception:
            error = "Registration failed. Try again."
            return render(request, "budgetwise/auth/register.html", {
                "username": username,
                "full_name": full_name,
                "general_error": error
            })
        login(request, user)
        return redirect("budgetwise:index")

    return render(request, "budgetwise/auth/register.html")


def logout_view(request):
    if not request.user.is_authenticated:
        return redirect("budgetwise:login")
    logout(request)
    return redirect("budgetwise:login")
