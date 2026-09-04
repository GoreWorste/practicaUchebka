from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import *
from .forms import *


def main(request):
    return render(request, 'main.html')


def about(request):
    return render(request, 'about.html')


def contkti(request):
    return render(request, 'contkti.html')


def weinmap(request):
    return render(request, 'weinmap.html')


def products(request):
    return render(request, 'products.html')


def category_page(request):
    categories = category.objects.all()
    return render(request, 'category.html', {'categories': categories})


def allproducts(request):
    return render(request, 'allproducts.html', {
        'donuts': donut.objects.filter(if_exist=True),
    })


@login_required
def buscket(request):
    return render(request, 'buscket.html')


class DonutListView(ListView):
    model = donut
    template_name = 'colothes/colothes_list.html'
    context_object_name = 'donut_list'


class DonutDetailView(DetailView):
    model = donut
    template_name = 'colothes/colothes_ditail.html'
    context_object_name = 'donut'


class ClothesCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'donut.add_donut'
    model = donut
    form_class = donutForm
    template_name = 'colothes/colothes_from.html'
    success_url = reverse_lazy('donut_list')


class ClothesUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'donut.change_donut'
    model = donut
    form_class = donutForm
    template_name = 'colothes/colothes_from.html'
    success_url = reverse_lazy('donut_list')


class ClothesDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'donut.delete_donut'
    model = donut
    template_name = 'colothes/colothes_confirm_delite.html'
    success_url = reverse_lazy('donut_list')


class CategoryListView(ListView):
    model = category
    template_name = 'category/category_list.html'
    context_object_name = 'category_list'


class CategoryDetailView(DetailView):
    model = category
    template_name = 'category/category_ditail.html'
    context_object_name = 'category'


class CategoryCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'donut.add_category'
    model = category
    form_class = categoryForm
    template_name = 'category/category_from.html'
    success_url = reverse_lazy('category_list')


class CategoryUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'donut.change_category'
    model = category
    form_class = categoryForm
    template_name = 'category/category_from.html'
    success_url = reverse_lazy('category_list')


class CategoryDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'donut.delete_category'
    model = category
    template_name = 'category/category_confirm_delite.html'
    success_url = reverse_lazy('category_list')


class CollectionListView(ListView):
    model = collection
    template_name = 'collection/collection_list.html'
    context_object_name = 'collection_list'


class CollectionDetailView(DetailView):
    model = collection
    template_name = 'collection/collection_ditail.html'
    context_object_name = 'collection'


class CollectionCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'donut.add_collection'
    model = collection
    form_class = collectionForm
    template_name = 'collection/collection_from.html'
    success_url = reverse_lazy('collection_list')


class CollectionUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'donut.change_collection'
    model = collection
    form_class = collectionForm
    template_name = 'collection/collection_from.html'
    success_url = reverse_lazy('collection_list')


class CollectionDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'donut.delete_collection'
    model = collection
    template_name = 'collection/collection_confirm_delite.html'
    success_url = reverse_lazy('collection_list')


class ShopListView(ListView):
    model = shop
    template_name = 'shop/shop_list.html'
    context_object_name = 'shop_list'


class ShopDetailView(DetailView):
    model = shop
    template_name = 'shop/shop_ditail.html'
    context_object_name = 'shop'


class ShopCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'donut.add_shop'
    model = shop
    form_class = shopForm
    template_name = 'shop/shop_from.html'
    success_url = reverse_lazy('shop_list')


class ShopUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'donut.change_shop'
    model = shop
    form_class = shopForm
    template_name = 'shop/shop_from.html'
    success_url = reverse_lazy('shop_list')


class ShopDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'donut.delete_shop'
    model = shop
    template_name = 'shop/shop_confirm_delite.html'
    success_url = reverse_lazy('shop_list')


class PromotionListView(ListView):
    model = promotion
    template_name = 'promotion/promotion_list.html'
    context_object_name = 'promotion_list'


class PromotionDetailView(DetailView):
    model = promotion
    template_name = 'promotion/promotion_ditail.html'
    context_object_name = 'promotion'


class PromotionCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'donut.add_promotion'
    model = promotion
    form_class = promotionForm
    template_name = 'promotion/promotion_from.html'
    success_url = reverse_lazy('promotion_list')


class PromotionUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'donut.change_promotion'
    model = promotion
    form_class = promotionForm
    template_name = 'promotion/promotion_from.html'
    success_url = reverse_lazy('promotion_list')


class PromotionDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'donut.delete_promotion'
    model = promotion
    template_name = 'promotion/promotion_confirm_delite.html'
    success_url = reverse_lazy('promotion_list')
