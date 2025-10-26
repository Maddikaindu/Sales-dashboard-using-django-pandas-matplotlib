from django.contrib import admin
from .models import SalesFile
# Register your models here.
@admin.register(SalesFile)
class SalesFileAdmin(admin.ModelAdmin):
    list_display=('file','uploaded_at')