
from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    # Display columns
    list_display = (
        'id',
        'name',
        'category',
        'price',
        'stock',
        'is_available',
        'created_at',
        'modified_at',
    )

    # Clickable fields
    list_display_links = ('id', 'name')

    # Search functionality
    search_fields = (
        'name',
        'slug',
        'description',
        'category__name',
    )

    # Sidebar filters
    list_filter = (
        'category',
        'is_available',
        'created_at',
        'modified_at',
    )

    # Default sorting
    ordering = ('-created_at',)

    # Pagination
    list_per_page = 25

    # Read-only fields
    readonly_fields = (
        'created_at',
        'modified_at',
    )

    # Date-based navigation
    date_hierarchy = 'created_at'

    # Save buttons at top
    save_on_top = True

    # Optimize category relationship queries
    list_select_related = ('category',)
