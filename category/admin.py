
from django.contrib import admin
from .models import Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    # Columns displayed in admin list
    list_display = (
        'id',
        'name',
        'slug',
        'image',
    )

    # Clickable fields
    list_display_links = ('id', 'name')

    # Search functionality
    search_fields = (
        'name',
        'slug',
        'description',
    )

    # Right-side filters
    list_filter = (
        'name',
    )

    # Default sorting
    ordering = ('name',)

    # Records per page
    list_per_page = 20

    # Read-only field
    readonly_fields = ('id',)
