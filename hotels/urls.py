from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import HotelViewSet
from .views import hotel_list

router = DefaultRouter()
router.register(r'hotels', HotelViewSet, basename='hotel')

urlpatterns = [
    path('', include(router.urls)),
    path('hotels/', hotel_list, name='hotel_list'),
]
