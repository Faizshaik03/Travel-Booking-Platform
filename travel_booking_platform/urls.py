from django.contrib import admin
from django.urls import path, include
from .views import home

urlpatterns = [
    # Root homepage
    path('', home, name='home'),

    # Admin
    path('admin/', admin.site.urls),

    # Accounts (API + Templates)
    path('accounts/', include('accounts.urls')),       # frontend routes
    path('api/accounts/', include('accounts.urls')),  # API routes

    # Hotels
    path('hotels/', include('hotels.urls')),          # frontend routes
    path('api/', include('hotels.urls')),             # API routes

    # Flights
    path('flights/', include('flights.urls')),        # frontend routes
    path('api/', include('flights.urls')),            # API routes

    # Cabs
    path('cabs/', include('cabs.urls')),              # frontend routes
    path('api/', include('cabs.urls')),               # API routes

    # Bookings
    path('bookings/', include('bookings.urls')),      # frontend routes
    path('api/', include('bookings.urls')),           # API routes

    # Payments
    path('payments/', include('payments.urls')),      # frontend routes
    path('api/', include('payments.urls')),           # API routes

    # Reviews
    path('reviews/', include('reviews.urls')),        # frontend routes
    path('api/', include('reviews.urls')),            # API routes
]
