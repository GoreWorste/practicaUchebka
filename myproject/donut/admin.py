from django.contrib import admin
from .models import *


@admin.register(category)
class CategoryAdmin(admin.ModelAdmin):
    pass


@admin.register(collection)
class CollectionAdmin(admin.ModelAdmin):
    pass


@admin.register(shop)
class ShopAdmin(admin.ModelAdmin):
    pass


@admin.register(supplier)
class SupplierAdmin(admin.ModelAdmin):
    pass


@admin.register(ingredient)
class IngredientAdmin(admin.ModelAdmin):
    pass


@admin.register(donut)
class DonutAdmin(admin.ModelAdmin):
    pass


@admin.register(promotion)
class PromotionAdmin(admin.ModelAdmin):
    pass


@admin.register(review)
class ReviewAdmin(admin.ModelAdmin):
    pass
