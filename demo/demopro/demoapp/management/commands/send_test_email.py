from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from django.conf import settings


class Command(BaseCommand):
    help = 'Send a test email to verify email configuration'

    def add_arguments(self, parser):
        parser.add_argument(
            '--email',
            type=str,
            help='Email address to send test to',
            default=getattr(settings, 'ADMIN_EMAIL', 'akiyadav2002@gmail.com')
        )

    def handle(self, *args, **options):
        recipient_email = options['email']

        self.stdout.write(f"Attempting to send test email to: {recipient_email}")

        # Check email settings
        self.stdout.write("Checking email configuration...")
        self.stdout.write(f"EMAIL_HOST: {getattr(settings, 'EMAIL_HOST', 'Not set')}")
        self.stdout.write(f"EMAIL_PORT: {getattr(settings, 'EMAIL_PORT', 'Not set')}")
        self.stdout.write(f"EMAIL_HOST_USER: {getattr(settings, 'EMAIL_HOST_USER', 'Not set')}")
        self.stdout.write(f"DEFAULT_FROM_EMAIL: {getattr(settings, 'DEFAULT_FROM_EMAIL', 'Not set')}")

        try:
            send_mail(
                subject='Test Email from Django CRUD App',
                message='This is a test email to verify your email configuration is working correctly.\n\nIf you received this, your email settings are properly configured!',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[recipient_email],
                fail_silently=False,
            )
            self.stdout.write(
                self.style.SUCCESS(f'✅ Test email sent successfully to {recipient_email}!')
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'❌ Failed to send test email: {e}')
            )
            self.stdout.write(
                self.style.WARNING('💡 Please check your email configuration in settings.py')
            )
# python manage.py send_test_email --email akhilnommanchu@gmail.com