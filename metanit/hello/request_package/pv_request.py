""" Модуль для обработки запросов по pv и manufacturer"""
from django.shortcuts import render
from ..models_module import manufacturer_pv_work, comment_work
from . import common_request


def manufacturer_page(request, manufacturer_name: str):
    """
    Страница с информацией о manufacturer

    Функция вызывает обработку POST или GET запроса
    """
    manufacturer_model = manufacturer_pv_work.find_manufacturer(manufacturer_name)
    if request.method == "POST":
        # page = page_work.find_page("Контакты")
        return common_request.post_comment(request, manufacturer_model.object)
    else:
        return get_manufacturer_page(request, manufacturer_name)


def get_manufacturer_page(request, manufacturer_name: str):
    """
        Страница с информацией о производителе

        Название, описание, все его pv
        :param manufacturer_name: (str) Название производителя
        """
    manufacturer_model = manufacturer_pv_work.find_manufacturer(manufacturer_name)
    pv_list = manufacturer_pv_work.find_manufacturer_pv_list(manufacturer_name)
    all_manufacturer_all_pv_list = manufacturer_pv_work.make_manufacturers_pv_struct()

    comment_list = comment_work.find_comments_of_object(manufacturer_model.object)
    comment_form = comment_work.get_comment_form()

    context = {"header": manufacturer_model.object.name, "title": manufacturer_model.object.name,
               "pv_info_list": pv_list,
               "all_manufacturer_all_pv_list": all_manufacturer_all_pv_list, "comment_form": comment_form,
               "comment_list": comment_list}

    return render(request, "manufacturer_page.html", context=context)


def pv_page(request, manufacturer_name: str, pv_name: str):
    """
    Страница с информацией  о pv

    Функция вызывает обработку POST или GET запроса
    """
    pv_model = manufacturer_pv_work.find_pv_with_manufacturer(manufacturer_name, pv_name)
    if request.method == "POST":
        # page = page_work.find_page("Контакты")
        return common_request.post_comment(request, pv_model.object)
    else:
        return get_pv_page(request, manufacturer_name, pv_name)


def get_pv_page(request, manufacturer_name: str, pv_name: str):
    """
    Страница с информацией о pv

    Название, описание, оценка, фотокарточка
    :param manufacturer_name: (str) Название производителя
    :param pv_name: (str) Название pv
    """
    pv_model = manufacturer_pv_work.find_pv_with_manufacturer(manufacturer_name, pv_name)
    comment_list = comment_work.find_comments_of_object(pv_model.object)
    comment_form = comment_work.get_comment_form()
    pv_model = manufacturer_pv_work.find_pv_with_manufacturer(manufacturer_name, pv_name)
    context = {"header": pv_name, "title": pv_name, "pv_info": pv_model, "comment_form": comment_form,
               "comment_list": comment_list}
    return render(request, "pv_page.html", context=context)


def manufacturer_link_page(request):
    """
    Страница с ссылками на всех производителей и на все их pv
    """
    all_manufacturer_all_pv_list = manufacturer_pv_work.make_manufacturers_pv_struct()
    context = {"header": "Производители pv", "title": "Производители pv",
               "all_manufacturer_all_pv_list": all_manufacturer_all_pv_list}
    return render(request, "manufacturer_list_page.html", context=context)
