from django.conf import settings
from django.db import models


class Vehicle(models.Model):
	owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
	image = models.ImageField(upload_to='vehicles/', null=True, blank=True)
	make = models.CharField(max_length=100)
	model = models.CharField(max_length=100)
	year = models.PositiveIntegerField()
	price_per_day = models.DecimalField(max_digits=8, decimal_places=2)
	available = models.BooleanField(default=True)

	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self) -> str:
		return f"{self.make} {self.model} ({self.year})"
