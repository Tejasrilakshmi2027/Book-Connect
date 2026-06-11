from django.db import models
from django.contrib.auth.models import User


class Book(models.Model):
    CATEGORY_CHOICES = [
        ('sell', 'Sell'),
        ('rent', 'Rent'),
        ('exchange', 'Exchange'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=20, blank=True)
    price = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    description = models.TextField()
    image = models.ImageField(upload_to='books/')
    latitude = models.FloatField(null=True)
    longitude = models.FloatField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    STATUS_CHOICES = [
    ('available', 'Available'),
    ('sold', 'Sold'),
    ('borrowed', 'Borrowed'),
    ('exchanged', 'Exchanged'),
    ]

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='available'
    )

