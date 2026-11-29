
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Account


@admin.register(Account)
class AccountAdmin(UserAdmin):

    list_display = (
        'id',
        'first_name',
        'last_name',
        'username',
        'email',
        'phone_number',
        'date_joined',
        'last_login',
        'is_active',
        'is_staff',
        'is_superuser',
    )

    list_display_links = ('id', 'email')

    list_filter = (
        'is_active',
        'is_staff',
        'is_superuser',
        'date_joined',
    )

    search_fields = (
        'first_name',
        'last_name',
        'username',
        'email',
        'phone_number',
    )

    ordering = ('-date_joined',)

    list_per_page = 25

    readonly_fields = (
        'date_joined',
        'last_login',
    )

    filter_horizontal = (
        'groups',
        'user_permissions',
    )
