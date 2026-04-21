from django.urls import path

from backend.base import views
from .views import ProductListView, ProductDetailView

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('<int:pk>/', views.product_detail, name='product_detail'),
    ]