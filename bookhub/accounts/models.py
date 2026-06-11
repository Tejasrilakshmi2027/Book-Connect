from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    wallet = models.DecimalField(max_digits=8, decimal_places=2, default=0)

    sold_books = models.PositiveIntegerField(default=0)
    borrowed_books = models.PositiveIntegerField(default=0)
    exchanged_books = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.user.username
