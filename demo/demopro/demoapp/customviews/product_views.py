# demoapp/customviews/product_views.py
from django.urls import reverse_lazy
from .base_views import BaseListView, BaseCreateView, BaseUpdateView, BaseDetailView, BaseDeleteView
from ..models import Product
from ..forms import ProductForm


class ProductListView(BaseListView):
    model = Product
    template_name = 'demoapp/product_list.html'
    context_object_name = 'products'


class ProductCreateView(BaseCreateView):
    model = Product
    form_class = ProductForm
    template_name = 'demoapp/product_form.html'
    success_url = reverse_lazy('demoapp:product-list')
    success_message = "Product '%(name)s' was created successfully!"


class ProductUpdateView(BaseUpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'demoapp/product_form.html'
    success_url = reverse_lazy('demoapp:product-list')
    success_message = "Product '%(name)s' was updated successfully!"


class ProductDetailView(BaseDetailView):
    model = Product
    template_name = 'demoapp/product_detail.html'
    context_object_name = 'product'


class ProductDeleteView(BaseDeleteView):
    model = Product
    template_name = 'demoapp/product_confirm_delete.html'
    success_url = reverse_lazy('demoapp:product-list')
    success_message = "Product was deleted successfully!"