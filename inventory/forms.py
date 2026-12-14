from django import forms
from .models import Product, Sale

class ProductForm(forms.ModelForm):
    class Meta:
        model = ProductForm
        fields = ['name', 'category', 'price', 'stock', 'reorder_level']

class SaleForm(form.ModelForm):
    class Meta:
        model = Sale
        fields = ['product', 'quantity_sold']
