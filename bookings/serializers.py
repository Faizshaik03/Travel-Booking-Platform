from rest_framework import serializers
from .models import HotelBooking, FlightBooking, CabBooking

class HotelBookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelBooking
        fields = '__all__'

class FlightBookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = FlightBooking
        fields = '__all__'

class CabBookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = CabBooking
        fields = '__all__'
