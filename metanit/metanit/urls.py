from django.urls import path
from hello import views

urlpatterns = [
    path("", views.index),
    path("test_pv", views.pv_page)
    # path("contact/", views.contacts),
]