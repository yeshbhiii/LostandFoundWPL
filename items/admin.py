from django.contrib import admin
from .models import LostItem, FoundItem, Claim

admin.site.register(LostItem)

@admin.register(FoundItem)
class FoundItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'status')

    actions = ['mark_as_bidding']

    def mark_as_bidding(self, request, queryset):
        queryset.update(status='bidding')

@admin.register(Claim)
class ClaimAdmin(admin.ModelAdmin):
    list_display = ('user', 'item', 'status')