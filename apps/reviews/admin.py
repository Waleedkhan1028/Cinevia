from django.contrib import admin
from .models import Review


class ReviewAdmin(admin.ModelAdmin):

    list_display = [ 'movie','reviewer_name', 'rating']
    search_fields = ['reviewer_name', 'rating']

admin.site.register(Review, ReviewAdmin)

