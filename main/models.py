from django.db import models
from django.core.exceptions import ValidationError
# Create your models here.
class Category(models.Model):
    id = models.AutoField(primary_key=True,verbose_name='ID')
    name = models.CharField(max_length=100, unique=True,verbose_name='Name')
    image = models.ImageField(upload_to='avatars/', blank=True, null=True)
    
    
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
    

class Product(models.Model):
    id = models.AutoField(primary_key=True,verbose_name='ID')
    name = models.CharField(max_length=100,verbose_name='Name')
    description = models.TextField(verbose_name='Description')
    category = models.ForeignKey(Category, on_delete=models.CASCADE,verbose_name='Category')
    price = models.DecimalField(max_digits=10, decimal_places=2,verbose_name='Price')
    color = models.CharField(max_length=50,verbose_name='Color')
    image = models.ImageField(upload_to='avatars/', blank=True, null=True)
    
    def __str__(self):
        return self.name
    
    def clean(self):
        if self.price < 0:
            raise ValidationError('Price cannot be negative.')
        
    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'