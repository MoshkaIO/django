""" Модуль для обработки запросов главной страницы """
from ..scr_module import text_finder

from django.shortcuts import render


def index(request):
    header = "Главная"
    title = "Главная"
    text_block_list = text_finder.get_text_main_page()
    context = {"header": header, "title": title, "text_block_list": text_block_list}
    return render(request, "home_page.html", context=context)
