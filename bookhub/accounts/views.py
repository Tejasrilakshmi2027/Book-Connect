from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Profile
from books.models import Book
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Profile
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect
from django.contrib import messages

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please login.")
            return redirect("login")
    else:
        form = UserCreationForm()

    return render(request, "accounts/register.html", {"form": form})

@login_required
def profile_dashboard(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    return render(request, 'accounts/profile.html', {'profile': profile})


# @login_required
# def profile_dashboard(request):
#     profile, created = Profile.objects.get_or_create(user=request.user)

#     sold = Book.objects.filter(owner=request.user, status='sold')
#     borrowed = Book.objects.filter(status='borrowed')
#     exchanged = Book.objects.filter(owner=request.user, status='exchanged')
#     my_books = Book.objects.filter(owner=request.user)

#     return render(request, 'accounts/profile.html', {
#         'profile': profile,
#         'sold': sold,
#         'borrowed': borrowed,
#         'exchanged': exchanged,
#         'my_books': my_books
#     })
