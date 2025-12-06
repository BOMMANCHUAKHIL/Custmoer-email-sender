# demoapp/customviews/customer_views.py
from django.urls import reverse_lazy
from django.db import IntegrityError
from .base_views import BaseListView, BaseCreateView, BaseUpdateView, BaseDetailView, BaseDeleteView
from ..models import Customer
from ..forms import CustomerForm
from ..services import EmailService


class CustomerListView(BaseListView):
    model = Customer
    template_name = 'demoapp/customer_list.html'
    context_object_name = 'customers'


class CustomerCreateView(BaseCreateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'demoapp/customer_form.html'
    success_url = reverse_lazy('demoapp:customer-list')
    success_message = "Customer '%(name)s' was created successfully and welcome email sent!"

    def form_valid(self, form):
        try:
            response = super().form_valid(form)

            # Django's CreateView.form_valid() does this:
            # def form_valid(self, form):
            #     self.object = form.save()  # ← THIS SAVES TO DATABASE!
            #     return HttpResponseRedirect(self.get_success_url())
            # Send welcome email
            EmailService.send_customer_welcome_email(self.object)
            # Send admin notification
            EmailService.send_admin_notification(
                "New Customer Created",
                f"New customer {self.object.name} ({self.object.email}) has been created."
            )
            return response
        except IntegrityError:
            form.add_error('email', 'A customer with this email already exists.')
            return self.form_invalid(form)


class CustomerUpdateView(BaseUpdateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'demoapp/customer_form.html'
    success_url = reverse_lazy('demoapp:customer-list')
    success_message = "Customer '%(name)s' was updated successfully and notification email sent!"

    def form_valid(self, form):
        response = super().form_valid(form)
        # Send update notification email
        EmailService.send_customer_update_email(self.object)
        return response


class CustomerDetailView(BaseDetailView):
    model = Customer
    template_name = 'demoapp/customer_detail.html'
    context_object_name = 'customer'


class CustomerDeleteView(BaseDeleteView):
    model = Customer
    template_name = 'demoapp/customer_confirm_delete.html'
    success_url = reverse_lazy('demoapp:customer-list')
    success_message = "Customer was deleted successfully and confirmation email sent!"

    def delete(self, request, *args, **kwargs):
        customer = self.get_object()
        customer_email = customer.email
        customer_name = customer.name

        response = super().delete(request, *args, **kwargs)

        # Send deletion confirmation email
        EmailService.send_customer_deletion_email(customer_email, customer_name)

        # Send admin notification
        EmailService.send_admin_notification(
            "Customer Deleted",
            f"Customer {customer_name} ({customer_email}) has been deleted."
        )

        return response