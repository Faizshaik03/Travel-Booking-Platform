# Create your models here.
from django.db import models
from bookings.models import HotelBooking, FlightBooking, CabBooking
from cryptography.fernet import Fernet

# Generate a key (in production, store securely in environment variables)
key = Fernet.generate_key()
cipher_suite = Fernet(key)

class Payment(models.Model):
    booking_type_choices = [
        ('hotel', 'Hotel'),
        ('flight', 'Flight'),
        ('cab', 'Cab'),
    ]

    booking_type = models.CharField(max_length=10, choices=booking_type_choices)
    booking_id = models.PositiveIntegerField()  # store booking reference ID
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=50)  # e.g., Credit Card, UPI
    transaction_id = models.CharField(max_length=100, unique=True)
    payment_status = models.CharField(max_length=20, default="Pending")
    encrypted_data = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if self.payment_method:
            # Encrypt sensitive payment method before saving
            self.encrypted_data = cipher_suite.encrypt(self.payment_method.encode()).decode()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Payment {self.transaction_id} - {self.payment_status}"
