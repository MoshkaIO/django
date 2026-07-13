""" Модуль для обработки отладочных запросов"""
from django.shortcuts import render

from ..scr_module import md_work_2, md_work


def pv_page_name_debug(request, manufacturer_name):
    """
    Проверка извлечения информации о pv
    :param manufacturer_name: (str) Название производителя
    """
    header = manufacturer_name
    pv_search_result = md_work_2.get_info_md_filename(header)
    context = {"context": {"header": header, "title": header, "pv_info_list": pv_search_result}}
    return render(request, "empty.html", context=context)


def pv_page_template_debug(request):
    """ Проверка работы шаблонов. Используется заготовленный контекст"""
    context = {"header": "Название производителя pv", "title": "Название производителя pv",
               "pv_info_list": [
                   {"header": "Название вида pv",
                    "description": "Описание вида pv\nНесколько строк",
                    "rating": "Чел1: 10/10 \n Чел2: 0/10",
                    "image": "images/trollface.jpg"}]}
    return render(request, "manufacturer_page.html", context=context)


def pv_info_extract_debug(request):
    """ Проверка извлечения информации о pv. Просто текст"""
    header = "Double Tree"
    header = "Double Tree debug"
    pv_search_result = md_work.get_info_md_filename(header)
    context = {"context": {"header": header, "title": header, "pv_info_list": pv_search_result}}

    return render(request, "empty.html", context=context)
