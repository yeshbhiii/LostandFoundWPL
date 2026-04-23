from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from items.models import FoundItem
from .models import Bid

@login_required
def place_bid(request, item_id):
    item = get_object_or_404(FoundItem, id=item_id)

    if item.status != 'bidding':
        return redirect('home')

    if request.method == 'POST':
        Bid.objects.create(
            user=request.user,
            item=item,
            amount=request.POST['amount']
        )
        return redirect('home')

    return render(request, 'bid.html', {'item': item})