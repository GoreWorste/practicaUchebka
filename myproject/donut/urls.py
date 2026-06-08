from django.urls import path
from . import views

urlpatterns = [
    path('', views.main, name='main'),
    path('about/', views.about, name='about'),
    path('contkti/', views.contkti, name='contkti'),
    path('weinmap/', views.weinmap, name='weinmap'),
    path('products/', views.products, name='products'),
    path('category/', views.category, name='category'),
    path('allproducts/', views.allproducts, name='allproducts'),
    path('buscket/', views.buscket, name='buscket'),
]