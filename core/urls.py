from django.urls import path
from .views import (
    HomeView,
    healthcheck,
    CategoryListView,
    CategoryDetailView,
    ProductListView,
    ProductDetailView,
)

app_name = "core"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("healthz/", healthcheck, name="healthcheck"),
    path("categories/", CategoryListView.as_view(), name="category_list"),
    path("category/<slug:slug>/", CategoryDetailView.as_view(), name="category_detail"),
    path("products/", ProductListView.as_view(), name="product_list"),
    path("product/<slug:slug>/", ProductDetailView.as_view(), name="product_detail"),
]
