from django.urls import path
from hello import views

urlpatterns = [
    path("", views.index),
    path("test_pv", views.pv_page),
    path("test pv templates", views.pv_page_template_test),
    path("test pv info", views.pv_info_extract_test),
    path("pv_info/", views.manufacturer_link_page),
    path("pv_info/<str:pv_maker>/", views.pv_manufacturer_page_name),
    path("pv_info/<str:pv_maker>/<str:pv_name>", views.pv_page_name),
    path("pv_info_debug/<str:pv_maker>", views.pv_page_name_debug)
    # path("contact/", views.contacts),
]