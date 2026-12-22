from django.contrib import admin
from .models import Category, Product, BulkEnquiry, ContactMessage

admin.site.site_header = 'TEXORA Administration'
admin.site.site_title = 'TEXORA Admin'
admin.site.index_title = 'Wholesale Dashboard'

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'gsm', 'moq', 'active', 'featured']
    list_filter = ['category', 'active', 'featured']
    search_fields = ['name', 'fabric']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['active', 'featured']
    ordering = ['name']

@admin.register(BulkEnquiry)
class BulkEnquiryAdmin(admin.ModelAdmin):
    list_display = ['company', 'name', 'category', 'quantity', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['company', 'name', 'email']

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['subject', 'name', 'email', 'created_at']
    search_fields = ['subject', 'name', 'email']
