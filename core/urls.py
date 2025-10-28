from django.urls import path
from .views import (
    HomeView,
    healthcheck,
    CategoryListView,
    CategoryDetailView,
    ProductListView,
    ProductDetailView,
    cart_detail,
    cart_add,
    cart_update,
    cart_remove,
    checkout,
    payment_pending,
)

app_name = "core"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("healthz/", healthcheck, name="healthcheck"),
    path("categories/", CategoryListView.as_view(), name="category_list"),
    path("category/<slug:slug>/", CategoryDetailView.as_view(), name="category_detail"),
    path("products/", ProductListView.as_view(), name="product_list"),
    path("product/<slug:slug>/", ProductDetailView.as_view(), name="product_detail"),
    # Cart
    path("cart/", cart_detail, name="cart_detail"),
    path("cart/add/<int:product_id>/", cart_add, name="cart_add"),
    path("cart/update/<int:product_id>/", cart_update, name="cart_update"),
    path("cart/remove/<int:product_id>/", cart_remove, name="cart_remove"),
    # Checkout
    path("checkout/", checkout, name="checkout"),
    path("payment/pending/<int:order_id>/", payment_pending, name="payment_pending"),
]
