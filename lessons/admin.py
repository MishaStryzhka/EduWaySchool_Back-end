from django.contrib import admin

from .models import Lesson


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("order", "title", "version", "published")
    list_filter = ("published",)
    search_fields = ("title", "subtitle", "slug")

    def get_readonly_fields(self, request, obj=None):
        return () if request.user.has_perm("lessons.publish_lesson") else ("published",)

    def has_change_permission(self, request, obj=None):
        return super().has_change_permission(request, obj) and (
            not obj or not obj.published or request.user.has_perm("lessons.publish_lesson")
        )

    def has_delete_permission(self, request, obj=None):
        return super().has_delete_permission(request, obj) and request.user.has_perm("lessons.publish_lesson")
