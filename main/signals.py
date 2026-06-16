import os

from django.conf import settings
from django.dispatch import receiver
from django.db.models.signals import post_save, post_delete,pre_delete

from main.models import Product, Category

@receiver(pre_delete, sender=Product)
def delete_product_image(sender, instance, **kwargs):
    if instance.image:
        image_path = os.path.join(settings.MEDIA_ROOT, instance.image.name)
        if os.path.exists(image_path):
            os.remove(image_path)
@receiver(pre_delete, sender=Category)
def delete_category_image(sender, instance, **kwargs):
    if instance.image:
        image_path = os.path.join(settings.MEDIA_ROOT, instance.image.name)
        if os.path.exists(image_path):
            os.remove(image_path)
            
@receiver(post_delete, sender=Product)
def product_deleted(sender, instance, **kwargs):
    print(f'Product "{instance.name}" has been deleted.')

@receiver(post_delete, sender=Category)
def category_deleted(sender, instance, **kwargs):
    print(f'Category "{instance.name}" has been deleted.')

@receiver(post_save, sender=Product)
def product_saved(sender, instance, created, **kwargs): 
    if created:
        print(f'Product "{instance.name}" has been created.')
    else:
        print(f'Product "{instance.name}" has been updated.')
        
@receiver(post_save, sender=Category)
def category_saved(sender, instance, created, **kwargs):
    if created:
        print(f'Category "{instance.name}" has been created.')
    else:
        print(f'Category "{instance.name}" has been updated.')
