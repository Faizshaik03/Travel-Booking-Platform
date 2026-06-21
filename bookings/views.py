from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import HotelBooking, FlightBooking, CabBooking
from .serializers import HotelBookingSerializer, FlightBookingSerializer, CabBookingSerializer

class HotelBookingViewSet(viewsets.ModelViewSet):
    queryset = HotelBooking.objects.all()
    serializer_class = HotelBookingSerializer

class FlightBookingViewSet(viewsets.ModelViewSet):
    queryset = FlightBooking.objects.all()
    serializer_class = FlightBookingSerializer

class CabBookingViewSet(viewsets.ModelViewSet):
    queryset = CabBooking.objects.all()
    serializer_class = CabBookingSerializer


def booking_list(request):
    hotel_bookings = HotelBooking.objects.all()
    flight_bookings = FlightBooking.objects.all()
    cab_bookings = CabBooking.objects.all()
    return render(request, 'booking.html', {
        'hotel_bookings': hotel_bookings,
        'flight_bookings': flight_bookings,
        'cab_bookings': cab_bookings
    })
