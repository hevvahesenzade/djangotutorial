from django.contrib import admin
from .models import Blog,Category

class BlogAdmin(admin.ModelAdmin):
    siyahi_display = ("title")
    search_fields = ("title", "description",)


admin.site.register(Blog, BlogAdmin)
admin.site.register(Category)
