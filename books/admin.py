from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_date', 'language')
    list_filter = ('language', 'published_date')
    search_fields = ('title', 'author')
    date_hierarchy = 'published_date'
    ordering = ('-published_date',)
