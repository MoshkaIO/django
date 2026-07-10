from django.urls import path
from django.views.generic import RedirectView
from hello import views

urlpatterns = [
    path("", views.index),
    # path("test_pv", views.pv_page),

    path("pv_info/", views.manufacturer_link_page),
    path("pv_info/json", views.pv_json),
    path("pv_info/markdown/<str:manufacturer_name>/", views.manufacturer_markdown),
    path("pv_info/<str:manufacturer_name>/", views.manufacturer_page),
    path("pv_info/<str:manufacturer_name>/<str:pv_name>/", views.pv_page),
    path("success/", views.success),
    path("contacts/", views.contacts),
    path('favicon.ico',RedirectView.as_view(url='/static/favicon2.ico')),

    path("pv_info_debug/<str:manufacturer_name>", views.pv_page_name_debug),
    path("pv_info_debug/test pv templates", views.pv_page_template_debug),
    path("pv_info_debug/test pv info", views.pv_info_extract_debug),
    # path('signup/', views.signup_view, name='signup'),
    # path('login/', views.login_view, name='login'),
]