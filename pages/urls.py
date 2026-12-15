from django.urls import path
from django.views.generic import TemplateView


YOUTUBE_ID = "YReNnB9gMlE"

urlpatterns = [
    path("", TemplateView.as_view(template_name="intro.html"), name="intro"),
    path("history/", TemplateView.as_view(template_name="history.html"), name="history"),
    path("impacts/", TemplateView.as_view(template_name="impacts.html"), name="impacts"),
    path("social-good/", TemplateView.as_view(template_name="social_good.html"), name="social_good"),
    path("video/", TemplateView.as_view(template_name="video.html", extra_context={"youtube_id": YOUTUBE_ID}), name="video"),
]