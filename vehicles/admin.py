from django.contrib import admin
from .models import Vehicle


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
	list_display = ("id", "make", "model", "year", "price_per_day", "owner", "available")
	list_filter = ("available", "make", "year")
	search_fields = ("make", "model", "owner__username")
	readonly_fields = ("image_preview",)

	def image_preview(self, obj):
		if obj.image:
			return f"<img src='{obj.image.url}' style='max-height:200px;'/>"
		return "(no image)"
	image_preview.short_description = "Image Preview"
	image_preview.allow_tags = True
