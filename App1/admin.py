from django.contrib import admin
from .models import ytuser
from django.core.cache import cache
from django.contrib import messages

@admin.action(description='Clear Users Cache')
def clear_users_cache(modeladmin, request, queryset):
    cache.delete('users_data')
    messages.success(request, 'Users cache cleared successfully.')


@admin.register(ytuser)
class ytuserAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subscribers')
    search_fields = ('name', 'email')
    actions = [clear_users_cache]