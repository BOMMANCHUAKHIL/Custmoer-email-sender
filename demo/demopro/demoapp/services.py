from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags


class EmailService:
    @staticmethod
    def send_customer_welcome_email(customer):
        """Send welcome email when a new customer is created"""
        subject = f"Welcome to Our Service, {customer.name}!"
        html_message = render_to_string('emails/customer_welcome.html', {
            'customer': customer,
            'site_url': settings.SITE_URL
        })
        plain_message = strip_tags(html_message)

        send_mail(
            subject=subject,
            message=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[customer.email],
            html_message=html_message,
            fail_silently=False,
        )

    @staticmethod
    def send_customer_update_email(customer):
        """Send notification when customer details are updated"""
        subject = f"Your Account Has Been Updated"
        html_message = render_to_string('emails/customer_updated.html', {
            'customer': customer,
            'site_url': settings.SITE_URL
        })
        plain_message = strip_tags(html_message)

        send_mail(
            subject=subject,
            message=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[customer.email],
            html_message=html_message,
            fail_silently=False,
        )

    @staticmethod
    def send_customer_deletion_email(customer_email, customer_name):
        """Send notification when customer is deleted"""
        subject = "Account Deletion Confirmation"
        html_message = render_to_string('emails/customer_deleted.html', {
            'customer_name': customer_name,
            'site_url': settings.SITE_URL
        })
        plain_message = strip_tags(html_message)

        send_mail(
            subject=subject,
            message=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[customer_email],
            html_message=html_message,
            fail_silently=False,
        )

    @staticmethod
    def send_admin_notification(subject, message):
        """Send notification to admin"""
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.ADMIN_EMAIL],
            fail_silently=False,
        )