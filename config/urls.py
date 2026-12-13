from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import SimpleRouter

from lessons.views import Lessons

router = SimpleRouter()
router.register("lessons", Lessons)
urlpatterns = [path("admin/", admin.site.urls), path("api/v1/", include(router.urls))]
