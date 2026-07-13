""" Модуль для обработки запросов страницы с контактами """

from ..models_module import comment_work, page_work
from ..scr_module import text_finder

from django.shortcuts import render

from . import common_request


def contacts_main(request):
    if request.method == "POST":
        page = page_work.find_page("Контакты")
        return common_request.post_comment(request, page.object)
    else:
        return get_contact_page(request)


def get_contact_page(request):
    """ Показ страницы с контактами"""
    page_name = "Контакты"

    page = page_work.find_page(page_name)
    text_block_list = text_finder.get_text_contact_page()

    comment_form = comment_work.get_comment_form()
    comment_list = comment_work.find_comments_of_object(page.object)
    context = {"header": page_name, "title": page_name, "text_block_list": text_block_list, "comment_form": comment_form,
               "comment_list": comment_list}
    return render(request, "contact_page.html", context=context)
