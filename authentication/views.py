from django.conf import settings
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.sites.shortcuts import get_current_site
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.shortcuts import redirect, render
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode

from .tokens import generate_token


def home(request):
    context = {}
    if request.user.is_authenticated:
        context['firstname'] = request.user.first_name or request.user.username
    return render(request, "authentication/index.html", context)


def register(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        firstname = request.POST.get('firstname', '').strip()
        lastname = request.POST.get('lastname', '').strip()
        email = request.POST.get('email', '').strip().lower()
        pass1 = request.POST.get('pass1', '')
        pass_word_confirm = request.POST.get('pass_word_confirm', '')

        errors = []
        if not username or not firstname or not lastname or not email or not pass1:
            errors.append("All fields are required.")
        if username and len(username) > 25:
            errors.append("Username must be 25 characters or fewer.")
        if username and not username.isalnum():
            errors.append("Username must contain only letters and numbers.")
        if username and User.objects.filter(username__iexact=username).exists():
            errors.append("Username already exists.")
        if email:
            try:
                validate_email(email)
            except ValidationError:
                errors.append("Please enter a valid email address.")
            else:
                if User.objects.filter(email__iexact=email).exists():
                    errors.append("Email is already registered.")
        if pass1 and len(pass1) < 8:
            errors.append("Password must be at least 8 characters long.")
        if pass1 != pass_word_confirm:
            errors.append("Passwords do not match.")

        if errors:
            for error in errors:
                messages.error(request, error)
            return render(
                request,
                "authentication/register.html",
                {
                    'username': username,
                    'firstname': firstname,
                    'lastname': lastname,
                    'email': email,
                },
            )

        user = User.objects.create_user(
            username=username,
            email=email,
            password=pass1,
            first_name=firstname,
            last_name=lastname,
            is_active=False,
        )

        # Build activation link
        current_site = get_current_site(request)
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = generate_token.make_token(user)
        scheme = 'https' if request.is_secure() else 'http'
        activation_link = f"{scheme}://{current_site.domain}/activate/{uid}/{token}/"

        subject = "Activate your RLS account"
        message = (
            f"Hello {user.first_name},\n\n"
            f"Welcome to RLS (Register & Login System)! "
            f"Please confirm your email address by clicking the link below:\n\n"
            f"{activation_link}\n\n"
            f"If you did not create this account, you can safely ignore this email.\n\n"
            f"Best regards,\nMohannad Bassem"
        )

        try:
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [user.email],
                fail_silently=False,
            )
            messages.success(
                request,
                "Account created! Please check your email for the activation link before signing in.",
            )
        except Exception:
            messages.warning(
                request,
                "Account created, but we could not send the confirmation email. Please check email settings.",
            )

        return redirect('signin')

    return render(request, "authentication/register.html")


def activate(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and generate_token.check_token(user, token):
        user.is_active = True
        user.save(update_fields=['is_active'])
        messages.success(request, "Your account has been activated! You can now sign in.")
        return redirect('signin')

    messages.error(request, "The activation link is invalid or has expired.")
    return redirect('home')


def signin(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        pass1 = request.POST.get('pass1', '')

        if not username or not pass1:
            messages.error(request, "Username and password are required.")
            return render(request, "authentication/signin.html", {'username': username})

        existing_user = User.objects.filter(username__iexact=username).first()
        if existing_user is not None and not existing_user.is_active:
            if existing_user.check_password(pass1):
                messages.warning(
                    request,
                    "Please activate your account using the link sent to your email before signing in.",
                )
                return render(request, "authentication/signin.html", {'username': username})

        user = authenticate(request, username=username, password=pass1)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.first_name or user.username}!")
            return redirect('home')

        messages.error(request, "Invalid username or password.")
        return render(request, "authentication/signin.html", {'username': username})

    return render(request, "authentication/signin.html")


def signout(request):
    if request.method in ("POST", "GET"):
        logout(request)
        messages.success(request, "You have been logged out successfully.")
    return redirect('home')
