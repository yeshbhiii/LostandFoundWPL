from django.db import models
from django.contrib.auth.models import User

class FoundItem(models.Model):
    STATUS_CHOICES = [
        ('unclaimed', 'Unclaimed'),
        ('claimed', 'Claimed'),
        ('bidding', 'Bidding'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=100)
    date_found = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='unclaimed')

class LostItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=100)
    date_lost = models.DateField()

class Claim(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.ForeignKey(FoundItem, on_delete=models.CASCADE)
    description = models.TextField()
    status = models.CharField(max_length=20, default='pending')