from django.urls import path
from . import views

app_name = 'vehicles'

urlpatterns = [
    path('', views.vehicles_list, name='list'),
    path('<int:pk>/', views.vehicle_detail, name='detail'),
    path('booking/success/<int:pk>/', views.booking_success, name='booking_success'),
]
