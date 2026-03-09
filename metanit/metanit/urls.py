from django.urls import path
from hello import views

urlpatterns = [
    path("", views.index),
    path("test_pv", views.pv_page),
    path("test pv templates", views.pv_page_test)
    # path("contact/", views.contacts),
]