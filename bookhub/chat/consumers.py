import json
from channels.generic.websocket import AsyncWebsocketConsumer
from django.contrib.auth.models import User
from books.models import Book
from .models import Message

class ChatConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        self.book_id = self.scope['url_route']['kwargs']['book_id']
        self.other_user_id = self.scope['url_route']['kwargs']['user_id']

        self.room_name = f"chat_{self.book_id}_{min(self.scope['user'].id, self.other_user_id)}_{max(self.scope['user'].id, self.other_user_id)}"
        self.room_group_name = self.room_name

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        data = json.loads(text_data)
        message = data['message']

        sender = self.scope['user']
        receiver = User.objects.get(id=self.other_user_id)
        book = Book.objects.get(id=self.book_id)

        Message.objects.create(
            book=book,
            sender=sender,
            receiver=receiver,
            content=message
        )

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message,
                'sender': sender.username
            }
        )

    async def chat_message(self, event):
        await self.send(text_data=json.dumps(event))
