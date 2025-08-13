from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('profile_pic','address_line1','city','state','pincode','role')}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        (None, {'fields': ('first_name','last_name','email','profile_pic','address_line1','city','state','pincode','role')}),
    )
    list_display = ('username','first_name','last_name','email','role','city','state')
    list_filter = ('role','city','state')
