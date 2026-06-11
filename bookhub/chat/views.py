from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from books.models import Book
from .models import Message

@login_required
def chat_room(request, book_id, user_id):
    other_user = User.objects.get(id=user_id)
    book = Book.objects.get(id=book_id)

    messages = Message.objects.filter(
        book=book,
        sender=request.user,
        receiver=other_user
    ) | Message.objects.filter(
        book=book,
        sender=other_user,
        receiver=request.user
    )

    return render(request, 'chat/room.html', {
        'other_user': other_user,
        'book': book,
        'messages': messages.order_by('timestamp')
    })
