# demoapp/views.py
from .customviews import (
    # Customer Views
    CustomerListView,
    CustomerCreateView,
    CustomerUpdateView,
    CustomerDetailView,
    CustomerDeleteView,

    # Product Views
    ProductListView,
    ProductCreateView,
    ProductUpdateView,
    ProductDetailView,
    ProductDeleteView,
)

# Export all views for URLs
__all__ = [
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

# from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
# from django.urls import reverse_lazy
# from django.contrib import messages
# from django.contrib.messages.views import SuccessMessageMixin
# from django.db import IntegrityError
# from .models import Customer, Product
# from .forms import CustomerForm, ProductForm
# from .services import EmailService
#
#
# # Customer Views
# class CustomerListView(ListView):
#     model = Customer
#     template_name = 'demoapp/customer_list.html'
#     context_object_name = 'customers'
#     paginate_by = 10
#
#
# class CustomerCreateView(SuccessMessageMixin, CreateView):
#     model = Customer
#     form_class = CustomerForm
#     template_name = 'demoapp/customer_form.html'
#     success_url = reverse_lazy('demoapp:customer-list')
#     success_message = "Customer '%(name)s' was created successfully and welcome email sent!"
#
#     def form_valid(self, form):
#         try:
#             response = super().form_valid(form)
#             # Send welcome email
#             EmailService.send_customer_welcome_email(self.object)
#             # Send admin notification
#             EmailService.send_admin_notification(
#                 "New Customer Created",
#                 f"New customer {self.object.name} ({self.object.email}) has been created."
#             )
#             return response
#         except IntegrityError:
#             form.add_error('email', 'A customer with this email already exists.')
#             return self.form_invalid(form)
#
#
# class CustomerUpdateView(SuccessMessageMixin, UpdateView):
#     model = Customer
#     form_class = CustomerForm
#     template_name = 'demoapp/customer_form.html'
#     success_url = reverse_lazy('demoapp:customer-list')
#     success_message = "Customer '%(name)s' was updated successfully and notification email sent!"
#
#     def form_valid(self, form):
#         response = super().form_valid(form)
#         # Send update notification email
#         EmailService.send_customer_update_email(self.object)
#         return response
#
#
# class CustomerDetailView(DetailView):
#     model = Customer
#     template_name = 'demoapp/customer_detail.html'
#     context_object_name = 'customer'
#
#
# class CustomerDeleteView(SuccessMessageMixin, DeleteView):
#     model = Customer
#     template_name = 'demoapp/customer_confirm_delete.html'
#     success_url = reverse_lazy('demoapp:customer-list')
#     success_message = "Customer was deleted successfully and confirmation email sent!"
#
#     def delete(self, request, *args, **kwargs):
#         customer = self.get_object()
#         customer_email = customer.email
#         customer_name = customer.name
#
#         response = super().delete(request, *args, **kwargs)
#
#         # Send deletion confirmation email
#         EmailService.send_customer_deletion_email(customer_email, customer_name)
#
#         # Send admin notification
#         EmailService.send_admin_notification(
#             "Customer Deleted",
#             f"Customer {customer_name} ({customer_email}) has been deleted."
#         )
#
#
#         return response
#
#
# # Product Views
# class ProductListView(ListView):
#     model = Product
#     template_name = 'demoapp/product_list.html'
#     context_object_name = 'products'
#     paginate_by = 10
#
#
# class ProductCreateView(SuccessMessageMixin, CreateView):
#     model = Product
#     form_class = ProductForm
#     template_name = 'demoapp/product_form.html'
#     success_url = reverse_lazy('demoapp:product-list')
#     success_message = "Product '%(name)s' was created successfully!"
#
#
# class ProductUpdateView(SuccessMessageMixin, UpdateView):
#     model = Product
#     form_class = ProductForm
#     template_name = 'demoapp/product_form.html'
#     success_url = reverse_lazy('demoapp:product-list')
#     success_message = "Product '%(name)s' was updated successfully!"
#
#
# class ProductDetailView(DetailView):
#     model = Product
#     template_name = 'demoapp/product_detail.html'
#     context_object_name = 'product'
#
#
# class ProductDeleteView(SuccessMessageMixin, DeleteView):
#     model = Product
#     template_name = 'demoapp/product_confirm_delete.html'
#     success_url = reverse_lazy('demoapp:product-list')
#     success_message = "Product was deleted successfully!"