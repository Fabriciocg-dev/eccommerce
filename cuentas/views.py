from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages

def login_usuario(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("/")
        else:
            messages.error(request, "Usuario o contraseña incorrectos.")

    return render(request, "cuentas/login.html")


def logout_usuario(request):
    logout(request)
    return redirect("/")


def registro_usuario(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        pass1 = request.POST.get("password1")
        pass2 = request.POST.get("password2")

        if pass1 != pass2:
            messages.error(request, "Las contraseñas no coinciden.")
            return redirect("/cuentas/registro/")

        if User.objects.filter(username=username).exists():
            messages.error(request, "El usuario ya existe.")
            return redirect("/cuentas/registro/")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=pass1
        )

        messages.success(request, "Cuenta creada correctamente. Ya puedes iniciar sesión.")
        return redirect("/cuentas/login/")

    return render(request, "cuentas/registro.html")
