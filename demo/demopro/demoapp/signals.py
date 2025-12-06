from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.contrib import messages
from .models import Customer
from .services import EmailService

# Example signals (you can add these later)
@receiver(post_save, sender=Customer)
def customer_saved_handler(sender, instance, created, **kwargs):
    """
    Signal handler for when a Customer is saved
    """
    if created:
        # New customer created
        print(f"New customer created: {instance.name}")
    else:
        # Customer updated
        print(f"Customer updated: {instance.name}")

@receiver(post_delete, sender=Customer)
def customer_deleted_handler(sender, instance, **kwargs):
    """
    Signal handler for when a Customer is deleted
    """
    print(f"Customer deleted: {instance.name}")

def demo():
    print("akhil")
def demo2():
    print("akhil after commiting i am going to the master")