from django.db import models

class Driver(models.Model):
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15, unique=True)

    def __str__(self):
        return self.name


class Cab(models.Model):
    driver = models.OneToOneField(Driver, on_delete=models.CASCADE, related_name="cab")
    vehicle_number = models.CharField(max_length=20, unique=True)
    vehicle_type = models.CharField(max_length=50)  # Sedan, SUV, Hatchback
    price_per_km = models.DecimalField(max_digits=6, decimal_places=2)
    availability = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.vehicle_type} - {self.vehicle_number}"
