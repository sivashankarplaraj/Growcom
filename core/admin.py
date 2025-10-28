from django.contrib import admin
from .models import Category, Product, Customer, CartItem, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
	list_display = ("name", "slug", "created_at")
	search_fields = ("name", "slug")
	prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
	list_display = ("name", "category", "price", "stock", "is_featured")
	list_filter = ("category", "is_featured")
	search_fields = ("name", "slug", "description")
	prepopulated_fields = {"slug": ("name",)}


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
	list_display = ("user", "phone", "city", "pincode")
	search_fields = ("user__username", "phone", "city", "pincode")


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
	list_display = ("user", "product", "quantity", "created_at")
	list_filter = ("created_at",)
	search_fields = ("user__username", "product__name")


class OrderItemInline(admin.TabularInline):
	model = OrderItem
	extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
	list_display = ("id", "user", "status", "total_amount", "payment_id", "created_at")
	list_filter = ("status", "created_at")
	search_fields = ("id", "user__username", "payment_id")
	inlines = [OrderItemInline]

# Register your models here.
