from .request_package import (contacts_request, common_request, demo_request, debug_request,
                              pv_request, main_page_request)

from django.http import JsonResponse, HttpResponseRedirect, HttpResponse

###########

# https://www.geeksforgeeks.org/python/user-authentication-system-using-django/

# from django.shortcuts import render, redirect
# from django.contrib import messages
# from django.contrib.auth import authenticate, login
# from django.contrib.auth.decorators import login_required
# from django.contrib.auth.models import User

###########

def index(request):
    """ Главная страница """
    return main_page_request.index(request)


def contacts(request):
    """ Страница с контактами """
    return contacts_request.contacts_main(request)


def pv_json(request):
    """ Просто страница с фуловым JSON"""
    return demo_request.show_full_json(request)


def manufacturer_markdown(request, manufacturer_name: str) -> HttpResponse:
    """
    Возвращает информацию о производителе в виде markdown
    :param manufacturer_name: (str) Название производителя
    """
    return demo_request.manufacturer_markdown(request, manufacturer_name)


def manufacturer_page(request, manufacturer_name: str):
    """
    Страница с информацией о производителе

    Название, описание, все его pv
    :param manufacturer_name: (str) Название производителя
    """
    return pv_request.manufacturer_page(request, manufacturer_name)


def pv_page(request, manufacturer_name: str, pv_name: str):
    """
    Страница с информацией информации о pv

    Название, описание, оценка, фотокарточка
    :param manufacturer_name: (str) Название производителя
    :param pv_name: (str) Название pv
    """
    return pv_request.pv_page(request, manufacturer_name, pv_name)


def manufacturer_link_page(request):
    """ Страница с ссылками на всех производителей и на все их pv """
    return pv_request.manufacturer_link_page(request)


def pv_page_name_debug(request, manufacturer_name: str):
    """
    Проверка извлечения информации о pv. Просто шаблоны

    :param manufacturer_name: (str) Название производителя
    """
    return debug_request.pv_page_name_debug(request, manufacturer_name)


def pv_info_extract_debug(request):
    """ Проверка извлечения информации о pv """
    return debug_request.pv_info_extract_debug(request)


def pv_page_template_debug(request):
    """ Проверка работы шаблонов. Используется заготовленный контекст """
    return debug_request.pv_page_template_debug(request)


def success(request, message, link):
    """
    Страница с успешным результатом

    Показывает сообщение и дает ссылку для дальнейшего перехода
    :param message: (str) Описание успешного результата
    :param link: (str) Ссылка для дальнейшего перехода
    """
    return common_request.success(request, message, link)
