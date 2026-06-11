from django.urls import path
from .views import add_book, home, my_books
from .views import search_books
from .views import nearby_books
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('add/', add_book, name='add_book'),
    path('my/', my_books, name='my_books'),
    path('search/', views.search_books, name='search'),
    path('nearby/', views.nearby_books, name='nearby_books'),

]

