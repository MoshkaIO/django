from django.urls import path
from hello import views

urlpatterns = [
    path("", views.index),
    # path("contact/", views.contacts),
]