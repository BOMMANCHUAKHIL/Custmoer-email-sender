from django.apps import AppConfig


class DemoappConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "demoapp"
    verbose_name = 'Demo Application'

    def ready(self):
        import demoapp.signals
