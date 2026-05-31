from django.shortcuts import render
from .scr_module import md_work, md_work_2
from .scr_module import text_finder
from .models_module import manufacturer_pv_work
from django.http import JsonResponse
from django.http import HttpResponse

from .models import Manufacturer, Pv

def index(request):
    header = "Главная"
    title = "Главная"
    text_block_list = text_finder.get_text_main_page()
    context = {"header": header, "title": title, "text_block_list": text_block_list}
    return render(request, "home_page.html", context=context)
    # return render(request, "index.html", context={"site": "METANIT.COM"})

def contacts(request):
    """ Страница с контактами"""
    header = "Контакты"
    title = "Контакты"
    text_block_list = text_finder.get_text_contact_page()
    context = {"header": header, "title": title, "text_block_list": text_block_list}
    return render(request, "home_page.html", context=context)
    # return render(request, "home_page.html")

def pv_json(request):
    """ Просто страница с фуловым JSON"""
    return JsonResponse(md_work_2.get_full_json_dict(), json_dumps_params={'ensure_ascii': False})

def manufacturer_markdown(request, pv_manufacturer:str):
    """Возвращает информацию о производителе в виде markdown"""
    return HttpResponse(md_work_2.get_manufacturer_markdown(pv_manufacturer))
    # return JsonResponse(md_work_2.get_manufacturer_markdown(pv_manufacturer),
    #                     json_dumps_params={'ensure_ascii': False}, safe=False)


# def pv_page(request):
#     """ Проверка извлечения информации о pv. Используются шаблоны"""
#     header = "Double Tree"
#     header = "Double Tree debug"
#     pv_search_result = md_work.get_info_md_filename(header)
#     context = {"header": header, "title": header, "pv_info_list": pv_search_result}
#     return render(request, "pv_list_page.html", context=context)


def pv_manufacturer_page_name(request, pv_manufacturer):
    """ Страница с информацией о производителе. Используются шаблоны"""
    # header = "Double Tree"
    header = pv_manufacturer
    pv_search_result = md_work_2.get_info_md_filename(header)
    manufacturer_info_list = md_work_2.get_link_struct()
    context = {"header": header, "title": header, "pv_info_list": pv_search_result,
               "manufacturer_info_list": manufacturer_info_list}
    return render(request, "pv_list_page.html", context=context)


def pv_page_name(request, pv_manufacturer_name, pv_name):
    """  Страница с информацией информации о pv. Используются шаблоны"""
    # header = "Double Tree"
    header = pv_manufacturer_name
    pv_search_result = md_work_2.get_manufacturer_info(header)
    pv_info = {}
    for pv in pv_search_result:
        if pv["header"] == pv_name:
            pv_info = pv
    context = {"header": pv_name, "title": pv_name, "pv_info": pv_info}

    pv_model = manufacturer_pv_work.find_pv_with_manufacturer(pv_manufacturer_name, pv_name)
    pv_info={"header": pv_model.name, "manufacturer": ""} #TODO доделать преобразование (временная мера)
    context = {"header": pv_name, "title": pv_name, "pv_info": pv_info}
    return render(request, "pv_page.html", context=context)


def manufacturer_link_page(request):
    manufacturer_info_list = md_work_2.get_link_struct()
    context = {"header": "Производители pv", "title": "Производители pv",
               "manufacturer_info_list": manufacturer_info_list}
    return render(request, "manufacturer_list_page.html", context=context)


def pv_page_name_debug(request, pv_maker):
    """ Проверка извлечения информации о pv. Просто шаблоны"""
    header = "Double Tree"
    header = pv_maker
    pv_search_result = md_work_2.get_info_md_filename(header)
    context = {"context": {"header": header, "title": header, "pv_info_list": pv_search_result}}
    return render(request, "empty.html", context=context)


def pv_info_extract_test(request):
    """ Проверка извлечения информации о pv. Просто текст"""
    header = "Double Tree"
    header = "Double Tree debug"
    pv_search_result = md_work.get_info_md_filename(header)
    context = {"context": {"header": header, "title": header, "pv_info_list": pv_search_result}}

    return render(request, "empty.html", context=context)


def pv_page_template_test(request):
    """ Проверка работы шаблонов. Используется заготовленный контекст"""
    context = {"header": "Название производителя pv", "title": "Название производителя pv",
               "pv_info_list": [
                   {"header": "Название вида pv",
                    "description": "Описание вида pv\nНесколько строк",
                    "rating": "Чел1: 10/10 \n Чел2: 0/10",
                    "image": "images/trollface.jpg"}]}
    return render(request, "pv_list_page.html", context=context)
