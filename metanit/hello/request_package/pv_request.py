""" Модуль для обработки запросов по pv и manufacturer"""
from django.shortcuts import render
from ..models_module import manufacturer_pv_work


def manufacturer_page(request, manufacturer_name: str):
    """
    Страница с информацией о производителе

    Название, описание, все его pv
    :param manufacturer_name: (str) Название производителя
    """
    manufacturer_model = manufacturer_pv_work.find_manufacturer(manufacturer_name)
    pv_list = manufacturer_pv_work.find_manufacturer_pv_list(manufacturer_name)
    all_manufacturer_all_pv_list = manufacturer_pv_work.make_manufacturers_pv_struct()

    context = {"header": manufacturer_model.object.name, "title": manufacturer_model.object.name, "pv_info_list": pv_list,
               "all_manufacturer_all_pv_list": all_manufacturer_all_pv_list}

    return render(request, "pv_list_page.html", context=context)


def pv_page(request, manufacturer_name: str, pv_name: str):
    """
    Страница с информацией информации о pv

    Название, описание, оценка, фотокарточка
    :param manufacturer_name: (str) Название производителя
    :param pv_name: (str) Название pv
    """
    pv_model = manufacturer_pv_work.find_pv_with_manufacturer(manufacturer_name, pv_name)
    context = {"header": pv_name, "title": pv_name, "pv_info": pv_model}
    return render(request, "pv_page.html", context=context)


def manufacturer_link_page(request):
    """
    Страница с ссылками на всех производителей и на все их pv
    """
    all_manufacturer_all_pv_list = manufacturer_pv_work.make_manufacturers_pv_struct()
    context = {"header": "Производители pv", "title": "Производители pv",
               "all_manufacturer_all_pv_list": all_manufacturer_all_pv_list}
    return render(request, "manufacturer_list_page.html", context=context)