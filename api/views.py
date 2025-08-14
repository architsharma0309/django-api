from rest_framework import generics, status
from rest_framework.response import Response
from .models import Currency
from .serializers import CurrencySerializer

class CurrencyListCreateView(generics.ListCreateAPIView):
    queryset = Currency.objects.all()
    serializer_class = CurrencySerializer

    def delete(self, request, *args, **kwargs):
        Currency.objects.all().delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class CurrencyDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Currency.objects.all()
    serializer_class = CurrencySerializer