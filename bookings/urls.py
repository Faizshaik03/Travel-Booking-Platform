from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import booking_list
from .views import HotelBookingViewSet, FlightBookingViewSet, CabBookingViewSet

router = DefaultRouter()
router.register(r'hotel-bookings', HotelBookingViewSet, basename='hotelbooking')
router.register(r'flight-bookings', FlightBookingViewSet, basename='flightbooking')
router.register(r'cab-bookings', CabBookingViewSet, basename='cabbooking')

urlpatterns = [
    path('', include(router.urls)),
    path('bookings/', booking_list, name='booking'),
]
