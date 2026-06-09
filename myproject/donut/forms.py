from django import forms
from .models import *


class categoryForm(forms.ModelForm):
    class Meta:
        model = category
        fields = '__all__'


class collectionForm(forms.ModelForm):
    class Meta:
        model = collection
        fields = '__all__'


class shopForm(forms.ModelForm):
    class Meta:
        model = shop
        fields = '__all__'


class promotionForm(forms.ModelForm):
    class Meta:
        model = promotion
        fields = '__all__'


class donutForm(forms.ModelForm):
    class Meta:
        model = donut
        fields = '__all__'
