from rest_framework import viewsets
from rest_framework.filters import SearchFilter

from .models import (
    category, collection, shop, supplier, ingredient, donut, promotion, review,
)
from .serializers import (
    CategorySerializer, CollectionSerializer, ShopSerializer, SupplierSerializer,
    IngredientSerializer, DonutSerializer, PromotionSerializer, ReviewSerializer,
)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = category.objects.all()
    serializer_class = CategorySerializer
    filter_backends = [SearchFilter]
    search_fields = ['name', 'description']


class CollectionViewSet(viewsets.ModelViewSet):
    queryset = collection.objects.all()
    serializer_class = CollectionSerializer
    filter_backends = [SearchFilter]
    search_fields = ['name', 'description']


class ShopViewSet(viewsets.ModelViewSet):
    queryset = shop.objects.all()
    serializer_class = ShopSerializer
    filter_backends = [SearchFilter]
    search_fields = ['name', 'address', 'phone', 'description']


class SupplierViewSet(viewsets.ModelViewSet):
    queryset = supplier.objects.all()
    serializer_class = SupplierSerializer
    filter_backends = [SearchFilter]
    search_fields = ['name', 'phone', 'email', 'address']


class IngredientViewSet(viewsets.ModelViewSet):
    queryset = ingredient.objects.all()
    serializer_class = IngredientSerializer
    filter_backends = [SearchFilter]
    search_fields = ['name', 'description']


class DonutViewSet(viewsets.ModelViewSet):
    queryset = donut.objects.all()
    serializer_class = DonutSerializer
    filter_backends = [SearchFilter]
    search_fields = ['name', 'description', 'glaze']


class PromotionViewSet(viewsets.ModelViewSet):
    queryset = promotion.objects.all()
    serializer_class = PromotionSerializer
    filter_backends = [SearchFilter]
    search_fields = ['name', 'description']


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = review.objects.all()
    serializer_class = ReviewSerializer
    filter_backends = [SearchFilter]
    search_fields = ['author_name', 'text']
