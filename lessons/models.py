from uuid import uuid4

from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, RegexValidator
from django.db import models
from rest_framework import serializers


class Line(serializers.Serializer):
    speaker = serializers.CharField()
    cs = serializers.CharField()
    uk = serializers.CharField()


class Answer(serializers.Serializer):
    text = serializers.CharField()
    feedback = serializers.CharField()
    correct = serializers.BooleanField(default=False)


class Question(serializers.Serializer):
    prompt = serializers.CharField()
    language = serializers.ChoiceField(choices=["cs", "uk"])
    answers = Answer(many=True, min_length=2)

    def validate_answers(self, answers):
        if sum(a["correct"] for a in answers) != 1:
            raise serializers.ValidationError("Позначте одну правильну відповідь.")
        return answers


class Content(serializers.Serializer):
    dialogue = Line(many=True, allow_empty=False)
    questions = Question(many=True, min_length=2, max_length=2)


class Lesson(models.Model):
    uid = models.CharField(max_length=64, unique=True, default=uuid4, editable=False)
    slug = models.SlugField(unique=True, validators=[RegexValidator(r"^[a-z0-9-]+$")])
    version = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    order = models.PositiveIntegerField(unique=True, validators=[MinValueValidator(1)])
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=200)
    topic = models.CharField(max_length=100)
    scene = models.TextField()
    audio = models.CharField(max_length=500, help_text="https://… або /audio/назва.mp3",
        validators=[RegexValidator(r"^(?:/audio/[a-z0-9-]+\.mp3|https://[\w.-]+/\S+)$")])
    dialogue = models.JSONField()
    questions = models.JSONField()
    task = models.TextField()
    label = models.TextField()
    starter = models.TextField()
    sample = models.TextField()
    check_text = models.TextField()
    phrase = models.TextField()
    translation = models.TextField()
    published = models.BooleanField(default=False)

    class Meta:
        ordering = ["order"]
        permissions = [("publish_lesson", "Може публікувати уроки")]

    def clean(self):
        content = Content(data={"dialogue": self.dialogue, "questions": self.questions})
        if not content.is_valid():
            raise ValidationError({k: str(v) for k, v in content.errors.items()})
        self.dialogue = content.validated_data["dialogue"]
        self.questions = content.validated_data["questions"]

    def __str__(self):
        return self.title
