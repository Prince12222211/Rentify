from django.conf import settings
from django.db import models
from django.utils import timezone

from vehicles.models import Vehicle


class Booking(models.Model):
	STATUS_CHOICES = [
		("pending", "Pending"),
		("confirmed", "Confirmed"),
		("cancelled", "Cancelled"),
	]

	vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE)
	user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
	start_date = models.DateField()
	end_date = models.DateField()
	total_price = models.DecimalField(max_digits=10, decimal_places=2)
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self) -> str:
		return f"Booking {self.id} - {self.vehicle} for {self.user}"

	def duration_days(self):
		return (self.end_date - self.start_date).days + 1

	def save(self, *args, **kwargs):
		if not self.total_price:
			days = self.duration_days()
			self.total_price = days * self.vehicle.price_per_day
		super().save(*args, **kwargs)
