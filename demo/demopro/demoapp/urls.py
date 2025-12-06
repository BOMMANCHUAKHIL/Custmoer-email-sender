from django.urls import path
from .customviews.customer_views import (
    CustomerListView, CustomerCreateView, CustomerDetailView,
    CustomerUpdateView, CustomerDeleteView
)
from .customviews.product_views import (
    ProductListView, ProductCreateView, ProductDetailView,
    ProductUpdateView, ProductDeleteView
)

app_name = 'demoapp'

urlpatterns = [
    # Customer URLs - Use the imported classes directly
    path('customers/', CustomerListView.as_view(), name='customer-list'),
    path('customers/create/', CustomerCreateView.as_view(), name='customer-create'),
    path('customers/<int:pk>/', CustomerDetailView.as_view(), name='customer-detail'),
    path('customers/<int:pk>/update/', CustomerUpdateView.as_view(), name='customer-update'),
    path('customers/<int:pk>/delete/', CustomerDeleteView.as_view(), name='customer-delete'),

    # Product URLs - Use the imported classes directly
    path('products/', ProductListView.as_view(), name='product-list'),
    path('products/create/', ProductCreateView.as_view(), name='product-create'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product-detail'),
    path('products/<int:pk>/update/', ProductUpdateView.as_view(), name='product-update'),
    path('products/<int:pk>/delete/', ProductDeleteView.as_view(), name='product-delete'),

    # Home page
    path('', CustomerListView.as_view(), name='home'),
]