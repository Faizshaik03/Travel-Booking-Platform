from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FlightViewSet

router = DefaultRouter()
router.register(r'flights', FlightViewSet, basename='flight')
from .views import flight_list

urlpatterns = [
    path('', include(router.urls)),
    path('flights/', flight_list, name='flight_list'),
]
