from django.contrib import admin
from .models import Product, Category

# ثبت Category به صورت ساده
admin.site.register(Category)

# ثبت Product با کلاس مدیریت
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'description', 'image', 'is_best_seller', 'is_new', 'category')
    list_filter = ('is_best_seller', 'is_new')

