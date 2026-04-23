from django.db import models
from django.contrib.auth.models import User
from items.models import FoundItem

class Bid(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.ForeignKey(FoundItem, on_delete=models.CASCADE)
    amount = models.IntegerField()