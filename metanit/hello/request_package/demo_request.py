""" Модуль для обработки демонстрационных запросов"""
from django.http import JsonResponse, HttpResponse
from ..scr_module import md_work_2


def show_full_json(request) -> JsonResponse:
    """ Выводит json с информацией обо всех pv"""
    return JsonResponse(md_work_2.get_full_json_dict(), json_dumps_params={'ensure_ascii': False})


def manufacturer_markdown(request, manufacturer_name: str) -> HttpResponse:
    """
    Возвращает информацию о производителе в виде markdown
    :param manufacturer_name: (str) Название производителя
    """
    manufacturer_markdown = md_work_2.get_manufacturer_markdown(manufacturer_name)
    return HttpResponse(manufacturer_markdown)
