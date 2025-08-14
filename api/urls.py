from django.urls import path
from .views import CurrencyListCreateView, CurrencyDetailView

urlpatterns = [
    path('currencies/', CurrencyListCreateView.as_view(), name='currency-list-create'),
    path('currencies/<int:pk>/', CurrencyDetailView.as_view(), name='currency-detail'),
]