from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CabViewSet
from .views import cab_list

router = DefaultRouter()
router.register(r'cabs', CabViewSet, basename='cab')

urlpatterns = [
    path('', include(router.urls)),
    path('cabs/', cab_list, name='cab_list'),
]
