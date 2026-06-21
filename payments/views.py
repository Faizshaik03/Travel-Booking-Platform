from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Payment
from .serializers import PaymentSerializer

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer

def payment_list(request):
    payments = Payment.objects.all()
    return render(request, 'payment.html', {'payments': payments})