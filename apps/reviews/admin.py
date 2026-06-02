from django.contrib import admin
from .models import Review

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):

    list_display = [ 'movie','reviewer_name', 'rating']
    search_fields = ['title']



