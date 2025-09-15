from django.contrib import admin
from .models import News, NewsImage

class NewsImageInline(admin.TabularInline):   # Inline form for multiple images
    model = NewsImage
    extra = 1   # how many empty slots to show by default

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('headline', 'location', 'author', 'created_at')
    search_fields = ('headline', 'subheadline', 'location')
    list_filter = ('created_at', 'location')
    inlines = [NewsImageInline]   # allows adding images inside News form
