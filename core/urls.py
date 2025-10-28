from django.urls import path
from .views import HomeView, healthcheck

app_name = "core"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("healthz/", healthcheck, name="healthcheck"),
]
