# Register your models here.
from django.contrib import admin
from .models import Hotel, Room, RoomType, Amenity

admin.site.register(Hotel)
admin.site.register(Room)
admin.site.register(RoomType)
admin.site.register(Amenity)
