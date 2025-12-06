# demoapp/customviews/base_views.py
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib.messages.views import SuccessMessageMixin


class BaseListView(ListView):
    """Base ListView with common configuration"""
    paginate_by = 10
    context_object_name = None
    template_name = None


class BaseCreateView(SuccessMessageMixin, CreateView):
    """Base CreateView with common configuration"""
    template_name = None
    success_message = None


class BaseUpdateView(SuccessMessageMixin, UpdateView):
    """Base UpdateView with common configuration"""
    template_name = None
    success_message = None


class BaseDetailView(DetailView):
    """Base DetailView with common configuration"""
    template_name = None
    context_object_name = None


class BaseDeleteView(SuccessMessageMixin, DeleteView):
    """Base DeleteView with common configuration"""
    template_name = None
    success_message = None