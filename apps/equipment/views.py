from rest_framework import viewsets, filters
from .models import Brand, Equipment
from .serializers import BrandSerializer, EquipmentSerializer


class BrandViewSet(viewsets.ModelViewSet):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']


class EquipmentViewSet(viewsets.ModelViewSet):
    queryset = Equipment.objects.select_related('brand').all()
    serializer_class = EquipmentSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['brand__name', 'model']
