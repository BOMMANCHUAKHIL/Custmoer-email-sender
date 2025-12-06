from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from django.conf import settings

class Command(BaseCommand):
    help = 'Send a test email to verify email configuration'

    def handle(self, *args, **options):
        try:
            send_mail(
                'Test Email from Django CRUD',
                'This is a test email to verify your email configuration.',
                settings.DEFAULT_FROM_EMAIL,
                [settings.ADMIN_EMAIL],
                fail_silently=False,
            )
            self.stdout.write(
                self.style.SUCCESS('Test email sent successfully!')
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Failed to send test email: {e}')
            )