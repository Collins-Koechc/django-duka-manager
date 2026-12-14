from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Q, F, Sum
from .models import Product, Sale
from .forms import ProductForm, SaleForm
# Create your views here.

@login_required
def dashboard(request):
    products = Product.objects.filters(user=request.user).order_by('name')
    query = request.GET.get('q')
    if query:
        products = products.filter(Q(name__icontain=query) | Q(category_incontains=query))

    low_stock_products = Product.objects.filter(user=request.user, stock__lte=('reorder_level'))


    total_revenue = Sale.objects.filter(product__user=request.user).aggregate(Sum('total_amount'))['total_amount__sum'] or 0


    if request.method == 'POST':
        product_form = ProductForm(request.POST)
        if product_form.is_valid():
            product = product_form.save(commit=False)
            product.user = request.user
            product.save
            messages.success(request, f"Added {product.name} to inventory!")
            return redirect('dashboard')
        else:
            product_form = productForm()

        sale_form = SaleForm()
        sale_form.fields['product'].queryset = Product.objects.filter(user=request.user)

        context = {
            'products': products,
            'low_stock_products': low_stock_products,
            'total_revenue': total_revenue,
            'product_form': product_form,
            'sale_form': sale_form,
            'query':query,

        }   
        return render(request, 'inventory/dashboard.html', context)

@login_required
def record_sale(request):
    if request.mothod == 'POST':
        form = SaleForm(request.POST)
        form.fields['product'].queryset = Product.objects.filter(user=request.user)
        if form.is_valid():
            sale = form.save(commit=False)
            product = sales.product

            if sale.quantity_sold > product.stock:
                messages.error(request, f"Not enough Stock! Only {product.stock} units of {product.name} left.")
                return redirect('dashboard')


            sale.total_amount = product.price * sale.quantity_sold 
            sale.save

            product.stock = F('stock') - sale.quantity_sold
            product.save()

            messages.success(
                request, f"Sold {sale.quantity_sold} x {product.name} for KES {sale.total_amount}!"

            )
            return redirect('dashboard')

@login_required
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk, user=request.user)
    product.delete()
    messages.success(request, f"Deleted {product.name}.")
    return redirect ('Dashboard')


def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'inventory/signup.html', {'form: form'})            


