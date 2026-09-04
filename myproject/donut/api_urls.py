from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .api_views import (
    CategoryViewSet, CollectionViewSet, ShopViewSet, SupplierViewSet,
    IngredientViewSet, DonutViewSet, PromotionViewSet, ReviewViewSet,
)

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'collections', CollectionViewSet)
router.register(r'shops', ShopViewSet)
router.register(r'suppliers', SupplierViewSet)
router.register(r'ingredients', IngredientViewSet)
router.register(r'donuts', DonutViewSet)
router.register(r'promotions', PromotionViewSet)
router.register(r'reviews', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
