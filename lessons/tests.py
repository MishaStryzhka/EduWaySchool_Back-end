from django.contrib.auth.models import Permission, User
from django.core.exceptions import ValidationError
from django.test import TestCase

from .models import Lesson


class LessonTests(TestCase):
    def setUp(self):
        question = {"language": "cs", "prompt": "Kdy?", "answers": [
            {"text": "Dnes", "correct": True, "feedback": "Так"},
            {"text": "Tady", "feedback": "Це місце"},
        ]}
        self.lesson = Lesson(slug="termin", order=1, title="Час", subtitle="Termín",
            topic="Час", scene="Зустріч", audio="/audio/termin.mp3",
            dialogue=[{"speaker": "Eva", "cs": "Kdy?", "uk": "Коли?"}],
            questions=[question, question], task="Дата", label="Дата", starter="Dnes",
            sample="Dnes", check_text="Коли?", phrase="Dnes", translation="Сьогодні")
        self.lesson.full_clean()
        self.lesson.save()

    def test_public_read_only(self):
        url = "/api/v1/lessons/"
        self.assertEqual(self.client.get(url).json(), [])
        self.assertEqual(self.client.get(url+"termin/").status_code, 404)
        self.lesson.published = True
        self.lesson.save()
        data = self.client.get(url+"termin/").json()
        self.assertEqual(data["check"], "Коли?")
        self.assertEqual(data["id"], str(self.lesson.uid))
        self.assertEqual(self.client.get(url).json(), [data])
        self.assertEqual(self.client.post(url, {}).status_code, 405)

    def test_ambiguous_answer(self):
        self.lesson.questions[0]["answers"][1]["correct"] = True
        with self.assertRaises(ValidationError):
            self.lesson.full_clean()

    def test_author_cannot_publish(self):
        author = User.objects.create_user("author", is_staff=True)
        author.user_permissions.add(Permission.objects.get(codename="change_lesson"))
        self.client.force_login(author)
        url = f"/admin/lessons/lesson/{self.lesson.pk}/change/"
        self.assertNotContains(self.client.get(url), 'name="published"')
        self.lesson.published = True
        self.lesson.save()
        self.assertEqual(self.client.post(url, {"title": "X"}).status_code, 403)
