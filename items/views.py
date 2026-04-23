from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import timedelta

from .models import FoundItem, LostItem, Claim
from bidding.models import Bid


@login_required
def home(request):
    # auto 3-day bidding
    three_days_ago = timezone.now().date() - timedelta(days=3)

    FoundItem.objects.filter(
        status='unclaimed',
        date_found__lte=three_days_ago
    ).update(status='bidding')

    items = FoundItem.objects.all()

    for item in items:
        item.highest_bid = Bid.objects.filter(item=item).order_by('-amount').first()

    return render(request, 'home.html', {'found_items': items})


@login_required
def claim_item(request, item_id):
    item = get_object_or_404(FoundItem, id=item_id)

    if item.status != 'unclaimed':
        return redirect('home')

    if request.method == 'POST':
        Claim.objects.create(
            user=request.user,
            item=item,
            description=request.POST['description']
        )
        return redirect('home')

    return render(request, 'claim.html', {'item': item})


@login_required
def report_lost(request):
    matches = []

    if request.method == 'POST':
        title = request.POST['title']
        location = request.POST['location']
        description = request.POST['description']

        LostItem.objects.create(
            user=request.user,
            title=title,
            description=description,
            location=location,
            date_lost=timezone.now().date()
        )

        matches = FoundItem.objects.filter(
            title__icontains=title,
            location__icontains=location,
            status='unclaimed'
        )

    return render(request, 'report_lost.html', {'matches': matches})


@login_required
def dashboard(request):
    return render(request, 'dashboard.html', {
        'claims': Claim.objects.filter(user=request.user),
        'bids': Bid.objects.filter(user=request.user)
    })