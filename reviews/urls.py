from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ReviewViewSet
from .views import review_list

router = DefaultRouter()
router.register(r'reviews', ReviewViewSet, basename='review')

urlpatterns = [
    path('', include(router.urls)),
    path('reviews/', review_list, name='review'),
]
