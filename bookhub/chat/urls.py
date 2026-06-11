from django.urls import path
from .views import chat_room

app_name = 'chat'

urlpatterns = [
    path('<int:book_id>/<int:user_id>/', chat_room, name='room'),
]

