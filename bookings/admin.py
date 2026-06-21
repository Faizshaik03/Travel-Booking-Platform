# Register your models here.
from django.contrib import admin
from .models import HotelBooking, FlightBooking, CabBooking

admin.site.register(HotelBooking)
admin.site.register(FlightBooking)
admin.site.register(CabBooking)
