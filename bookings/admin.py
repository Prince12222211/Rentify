from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
	list_display = ("id", "vehicle", "user", "start_date", "end_date", "total_price", "status")
	list_filter = ("status",)
	search_fields = ("vehicle__make", "vehicle__model", "user__username")
