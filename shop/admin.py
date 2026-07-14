from django.contrib import admin
from .models import Product, Order

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price', 'image_url')
    search_fields = ('name', 'description')
    list_filter = ('price',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'customer_name', 'customer_email', 'quantity', 'total_amount', 'order_date')
    search_fields = ('customer_name', 'customer_email', 'product__name')
    list_filter = ('order_date', 'product')
    readonly_fields = ('order_date',)
