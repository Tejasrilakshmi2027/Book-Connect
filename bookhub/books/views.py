from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import BookForm
from django.shortcuts import render
from django.db.models import Q
from .models import Book
from math import radians, cos, sin, acos
from .models import Book
from django.db.models import Q
from .models import Book
from django.shortcuts import render
from django.db.models import Q
from .models import Book
from math import radians, cos, sin, acos
from django.shortcuts import render
from .models import Book

def nearby_books(request):
    user_lat = request.GET.get('lat')
    user_lng = request.GET.get('lng')

    books = []

    if user_lat and user_lng:
        user_lat = float(user_lat)
        user_lng = float(user_lng)

        for book in Book.objects.exclude(latitude=None).exclude(longitude=None):
            distance = acos(
                sin(radians(user_lat)) * sin(radians(book.latitude)) +
                cos(radians(user_lat)) * cos(radians(book.latitude)) *
                cos(radians(book.longitude) - radians(user_lng))
            ) * 6371  # Earth radius in KM

            if distance <= 10:  # 10 KM radius
                book.distance = round(distance, 2)
                books.append(book)

    return render(request, 'books/nearby.html', {'books': books})





def search_books(request):
    query = request.GET.get('q')

    books = Book.objects.all()

    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(id__icontains=query)
        )

    return render(request, 'books/search.html', {
        'books': books,
        'query': query
    })

def home(request):
    books = Book.objects.all().order_by('-id')
    return render(request, 'books/home.html', {'books': books})

@login_required
def add_book(request):
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save(commit=False)
            book.owner = request.user
            book.save()
            return redirect('home')  # make sure 'home' exists
    else:
        form = BookForm()

    return render(request, 'books/add_book.html', {'form': form})





def nearby_books(request):
    user_lat = float(request.GET.get('lat'))
    user_lng = float(request.GET.get('lng'))

    books = Book.objects.extra(
        where=[
            """acos(
                sin(radians(%s)) * sin(radians(latitude)) +
                cos(radians(%s)) * cos(radians(latitude)) *
                cos(radians(longitude) - radians(%s))
            ) < 0.05"""
        ],
        params=[user_lat, user_lat, user_lng]
    )

    return render(request, 'books/nearby.html', {'books': books})
@login_required
def my_books(request):

    books = Book.objects.filter(owner=request.user)

    return render(request, "books/my_books.html", {
        "books": books
    })