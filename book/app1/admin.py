from django.contrib import admin
from .models import book

class bookadmin(admin.ModelAdmin):
    list_display=['author','title','page','price']

admin.site.register(book,bookadmin)