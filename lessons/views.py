from rest_framework import serializers, viewsets

from .models import Lesson


class LessonSerializer(serializers.ModelSerializer):
    id = serializers.CharField(source="uid")
    check = serializers.CharField(source="check_text")
    courseId = serializers.CharField(default="daily-conversations")
    moduleId = serializers.CharField(default="module-001")

    class Meta:
        model = Lesson
        fields = ("id", "courseId", "moduleId", "slug", "order", "version", "title",
                  "subtitle", "topic", "scene", "audio", "dialogue", "questions",
                  "task", "label", "starter", "sample", "check", "phrase", "translation")


class Lessons(viewsets.ReadOnlyModelViewSet):
    queryset = Lesson.objects.filter(published=True)
    serializer_class = LessonSerializer
    lookup_field = "slug"
