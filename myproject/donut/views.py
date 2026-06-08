from django.shortcuts import render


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


def category(request):
    return render(request, 'category.html')


def allproducts(request):
    return render(request, 'allproducts.html')


def buscket (request):
    return render(request, 'buscket.html')