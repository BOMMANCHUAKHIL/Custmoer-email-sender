from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages

class SuccessMessageMixin:
    """
    Custom mixin to add success messages to class-based views
    """
    success_message = ""

    def form_valid(self, form):
        response = super().form_valid(form)
        success_message = self.get_success_message(form.cleaned_data)
        if success_message:
            messages.success(self.request, success_message)
        return response

    def get_success_message(self, cleaned_data):
        return self.success_message % cleaned_data

class StaffRequiredMixin(LoginRequiredMixin):
    """
    Mixin to require staff status
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_staff:
            messages.error(request, "You don't have permission to access this page.")
            return self.handle_no_permission()
        return super().dispatch(request, *args, **kwargs)