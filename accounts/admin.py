from django.contrib import admin
from .models import Account


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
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