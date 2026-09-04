from rest_framework import serializers
from .models import (
    category, collection, shop, supplier, ingredient, donut, promotion, review,
)


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = category
        fields = '__all__'


class CollectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = collection
        fields = '__all__'


class ShopSerializer(serializers.ModelSerializer):
    class Meta:
        model = shop
        fields = '__all__'


class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = supplier
        fields = '__all__'


class IngredientSerializer(serializers.ModelSerializer):
    class Meta:
        model = ingredient
        fields = '__all__'


class DonutSerializer(serializers.ModelSerializer):
    class Meta:
        model = donut
        fields = '__all__'


class PromotionSerializer(serializers.ModelSerializer):
    class Meta:
        model = promotion
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = review
        fields = '__all__'
