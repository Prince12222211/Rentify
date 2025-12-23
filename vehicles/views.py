from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.contrib import messages
from django.utils import timezone
from datetime import datetime

from .models import Vehicle
from bookings.models import Booking

def vehicles_list(request):
	vehicles = Vehicle.objects.filter(available=True).order_by('make', 'model')
	return render(request, 'vehicles/vehicles_list.html', {'vehicles': vehicles})

def vehicle_detail(request, pk):
	vehicle = get_object_or_404(Vehicle, pk=pk)

	if request.method == 'POST':
		# require login for booking
		if not request.user.is_authenticated:
			return redirect(f"{reverse('login')}?next={request.path}")
		start = request.POST.get('start_date')
		end = request.POST.get('end_date')
		if not start or not end:
			messages.error(request, 'Please provide start and end dates.')
			return redirect(reverse('vehicles:detail', args=[pk]))

		try:
			start_date = datetime.fromisoformat(start).date()
			end_date = datetime.fromisoformat(end).date()
		except ValueError:
			messages.error(request, 'Invalid date format. Use YYYY-MM-DD.')
			return redirect(reverse('vehicles:detail', args=[pk]))

		if start_date > end_date:
			messages.error(request, 'Start date must be before end date.')
			return redirect(reverse('vehicles:detail', args=[pk]))

		days = (end_date - start_date).days + 1
		total = vehicle.price_per_day * days

		# Create booking. If user is anonymous, set user to None (or redirect to login)
		user = request.user if request.user.is_authenticated else None

		booking = Booking.objects.create(
			vehicle=vehicle,
			user=user,
			start_date=start_date,
			end_date=end_date,
			total_price=total,
			status='pending'
		)

		messages.success(request, 'Booking created (status: pending).')
		return redirect(reverse('vehicles:booking_success', args=[booking.id]))

	return render(request, 'vehicles/vehicle_detail.html', {'vehicle': vehicle})


def booking_success(request, pk):
	booking = get_object_or_404(Booking, pk=pk)
	return render(request, 'vehicles/booking_success.html', {'booking': booking})


# Create your views here.
