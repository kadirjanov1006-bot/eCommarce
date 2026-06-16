from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import Product,Category


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price', 'color', 'image')
    list_filter = ('category',)
    search_fields = ('name', 'description')
    ordering = ('id',)
    fieldsets = (
        (None, {
            'fields': ('name', 'description', 'category', 'price', 'color', 'image')
        }),
    )
    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return queryset.select_related('category')

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'image')
    search_fields = ('name',)
    ordering = ('id',)
    fieldsets = (
        (None, {
            'fields': ('name', 'image')
        }),
    )
