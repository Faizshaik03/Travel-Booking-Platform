from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Cab
from .serializers import CabSerializer

class CabViewSet(viewsets.ModelViewSet):
    queryset = Cab.objects.all()
    serializer_class = CabSerializer

def cab_list(request):
    cabs = Cab.objects.all()
    return render(request, 'cab_list.html', {'cabs': cabs})