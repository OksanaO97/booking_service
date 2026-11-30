from django.contrib import admin
from ..models import Comment
from django.utils.html import format_html

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ["text", "is_published", "rating", "display_photo"]
    list_filter = ("is_published", "rating")
    actions = ['change_is_published']

    @admin.action(description="Публиковать и скрывать выбранные комментарии")
    def change_is_published(self, request, queryset):
        for comment in queryset:
            comment.is_published = not comment.is_published
            comment.save(update_fields=['is_published'])

    @admin.display(empty_value='no photo')
    def display_photo(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" style="max-height: 60px; border-radius: 4px;" />',
                obj.photo.url,
            )
