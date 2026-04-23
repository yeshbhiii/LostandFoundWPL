from django.urls import path
from . import views

urlpatterns = [
    path('bid/<int:item_id>/', views.place_bid, name='place_bid'),
]