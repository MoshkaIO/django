from django.shortcuts import render
from .scr_module import md_work


def index(request):
    return render(request, "index.html", context={"site": "METANIT.COM"})


def pv_page(request):
    header = "Double Tree"
    pv_search_result = md_work.get_info_md_filename(header)
    context = {"header": header, "pv_info_list": pv_search_result}
    return render(request, "pv_list.html", context=context)



def pv_page_test(request):
    context = {"header": "Название производителя pv", "title": "Название производителя pv",
               "pv_info_list": [{"header": "Название вида pv", "description": "Описание вида pv\nНесколько строк"}]}
    return render(request, "pv_list.html", context=context)