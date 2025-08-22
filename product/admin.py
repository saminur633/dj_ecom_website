from django.contrib import admin
from .models import Category, Product, Slider

class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}  # ✅ fixed here

class ProductAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}  # ✅ fixed here

# Register models to admin panel
admin.site.register(Category, CategoryAdmin)
admin.site.register(Product, ProductAdmin)
admin.site.register(Slider)
