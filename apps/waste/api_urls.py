from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .api_views import (
    WasteCategoryViewSet,
    WasteTransactionViewSet,
)

router = DefaultRouter()

router.register(
    r'categories',
    WasteCategoryViewSet,
    basename='categories'
)

router.register(
    r'transactions',
    WasteTransactionViewSet,
    basename='transactions'
)

urlpatterns = [
    path('', include(router.urls)),
]