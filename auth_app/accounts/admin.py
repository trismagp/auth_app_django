# accounts/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.html import format_html
from accounts.models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    # Fields to display in the list view
    list_display = ['username', 'email', 'phone_number', 'first_name', 'last_name', 'is_staff', 'is_active', 'display_profile_picture']
    # Fields to filter by in the list view
    list_filter = ['is_staff', 'is_active', 'is_superuser']
    # Fields to search by
    search_fields = ['username', 'email', 'phone_number', 'first_name', 'last_name']
    # Default ordering
    ordering = ['username']
    
    # Fields to display in the edit view
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password')}),
        ('Personal Info', {'fields': ('first_name', 'last_name', 'phone_number', 'profile_picture')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    # Fields to display in the add user form
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'phone_number', 'first_name', 'last_name', 'password1', 'password2'),
        }),
    )
    
    # Method to display profile picture in list view
    def display_profile_picture(self, obj):
        if obj.profile_picture:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover;" />', obj.profile_picture.url)
        return "No image"
    display_profile_picture.short_description = 'Profile Picture'

# Register the CustomUser model with the custom admin class
admin.site.register(CustomUser, CustomUserAdmin)