from django.shortcuts import render
from .scr_module import md_work, md_work_2


def index(request):
    return render(request, "index.html", context={"site": "METANIT.COM"})


def pv_page(request):
    """ Проверка извлечения информации о pv. Используются шаблоны"""
    header = "Double Tree"
    header = "Double Tree debug"
    pv_search_result = md_work.get_info_md_filename(header)
    context = {"header": header, "title": header, "pv_info_list": pv_search_result}
    return render(request, "pv_list.html", context=context)


def pv_page_name(request, pv_maker):
    """ Проверка извлечения информации о pv. Используются шаблоны"""
    header = "Double Tree"
    header = pv_maker
    pv_search_result = md_work_2.get_info_md_filename(header)
    context = {"header": header, "title": header, "pv_info_list": pv_search_result}
    return render(request, "pv_list.html", context=context)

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
                    "rating":"Чел1: 10/10 \n Чел2: 0/10",
                    "image":"images/trollface.jpg"}]}
    return render(request, "pv_list.html", context=context)