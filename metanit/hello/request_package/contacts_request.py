""" Модуль для обработки запросов страницы с контактами """

from ..models_module import comment_work, page_work
from ..scr_module import text_finder
from ..forms import CommentForm

from django.http import HttpResponse
from django.shortcuts import render

from . import common_request


def contacts_main(request):
    if request.method == "POST":
        page = page_work.find_page("Контакты")
        return post_comment(request, page.object)
    else:
        return get_contact_page(request)


def post_comment(request, parent_object):
    """ Оставление комментария на странице """
    ready_form = CommentForm(request.POST)
    if ready_form.is_valid():
        username = request.POST.get("username")
        tittle = request.POST.get("tittle")
        description = request.POST.get("description")
        rating = request.POST.get("rating")
        comment = comment_work.create_comment({"username": username, "tittle": tittle, "description": description,
                                               "rating": rating, "parent_object": parent_object})
        return common_request.success(request=request, message="Комментарий оставлен", link="success/")
    else:
        return HttpResponse("Invalid data")


def get_contact_page(request):
    """ Показ страницы с контактами"""
    header = "Контакты"
    title = "Контакты"
    text_block_list = text_finder.get_text_contact_page()

    comment_form = CommentForm()
    comment_list = comment_work.find_all_comments()
    context = {"header": header, "title": title, "text_block_list": text_block_list, "comment_form": comment_form,
               "comment_list": comment_list}
    return render(request, "contact_page.html", context=context)
