from django.db import models

from django.contrib.auth.models import User

# Create your models here.
class Product(models.Model):
    CATEGORY_CHOICE = [
        ('Food', 'Food & Snacks'),
        ('Drinks', 'Drink & water'),
        ('Stationery', 'Stationery & Book'),
        ('Electronics', 'Electronics & Airtime'),
        ('Other', 'Other'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=140)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICE, default='Food')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    reorder_level = models.PositiveIntegerField(default=5)

    def __str__(self):
        return f"{self.name} ({self.stock} left)"

class Sale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity_sold = models.PositiveIntegerField()
    total_amount =models.DecimalField(max_digits=10, decimal_places=2)
    sold_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.product.name} x {self.quatity_sold}"