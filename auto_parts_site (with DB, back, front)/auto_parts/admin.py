from django.contrib import admin

from .models import AutoPart


@admin.register(AutoPart)
class AutoPartAdmin(admin.ModelAdmin):
    list_display = ("name", "article", "category", "price", "is_analog")
    list_filter = ("category", "is_analog")
    search_fields = ("name", "article", "car_models")
