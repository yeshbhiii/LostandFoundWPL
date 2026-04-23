from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('claim/<int:item_id>/', views.claim_item, name='claim_item'),
    path('report-lost/', views.report_lost, name='report_lost'),
    path('dashboard/', views.dashboard, name='dashboard'),
]