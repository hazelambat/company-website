# pages/urls.py
from django.urls import path
from .views import home_page_view, AboutPageView

urlpatterns = [
    path("about/", AboutPageView.as_view(), name="about"),  # add name
    path("", home_page_view, name="home"),  # add name
]
