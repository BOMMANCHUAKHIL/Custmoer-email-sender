# demoapp/customviews/__init__.py
from .base_views import (
    BaseListView,
    BaseCreateView,
    BaseUpdateView,
    BaseDetailView,
    BaseDeleteView
)

from .customer_views import (
    CustomerListView,
    CustomerCreateView,
    CustomerUpdateView,
    CustomerDetailView,
    CustomerDeleteView
)

from .product_views import (
    ProductListView,
    ProductCreateView,
    ProductUpdateView,
    ProductDetailView,
    ProductDeleteView
)

__all__ = [
    # Base Views
    'BaseListView',
    'BaseCreateView',
    'BaseUpdateView',
    'BaseDetailView',
    'BaseDeleteView',

    # Customer Views
    'CustomerListView',
    'CustomerCreateView',
    'CustomerUpdateView',
    'CustomerDetailView',
    'CustomerDeleteView',

    # Product Views
    'ProductListView',
    'ProductCreateView',
    'ProductUpdateView',
    'ProductDetailView',
    'ProductDeleteView',
]