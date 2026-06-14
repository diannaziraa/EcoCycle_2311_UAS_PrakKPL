from rest_framework import serializers
from .models import WasteCategory, WasteTransaction


class WasteCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = WasteCategory
        fields = '__all__'


class WasteTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = WasteTransaction
        fields = '__all__'