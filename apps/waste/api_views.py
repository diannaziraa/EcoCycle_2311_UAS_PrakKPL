from rest_framework import viewsets

from .models import WasteCategory, WasteTransaction
from .serializers import (
    WasteCategorySerializer,
    WasteTransactionSerializer,
)


class WasteCategoryViewSet(viewsets.ModelViewSet):
    queryset = WasteCategory.objects.all()
    serializer_class = WasteCategorySerializer


class WasteTransactionViewSet(viewsets.ModelViewSet):
    queryset = WasteTransaction.objects.all()
    serializer_class = WasteTransactionSerializer