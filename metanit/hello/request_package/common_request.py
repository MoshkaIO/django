""" Модуль для обработки общих запросов"""
from django.shortcuts import render
from django.http import HttpResponse
from ..forms import CommentForm
from ..models_module import comment_work


def success(request, message, link):
    """
    Страница с успешным результатом

    Показывает сообщение и дает ссылку для дальнейшего перехода
    :param message: (str) Описание успешного результата
    :param link: (str) Ссылка для дальнейшего перехода. Если пустая, то вернет на предыдущую страницу.
    """
    context = {"header": "Успешно!", "title": "Успешно!", "message_block":
        {"message": message, "link": link}}
    return render(request, "success_page.html", context=context)


def post_comment(request, parent_object):
    """
    Оставление комментария для объекта
    :param parent_object: (Object) Комментируемый объект
    """
    ready_form = CommentForm(request.POST)
    if ready_form.is_valid():
        username = request.POST.get("username")
        tittle = request.POST.get("tittle")
        description = request.POST.get("description")
        rating = request.POST.get("rating")
        comment_work.create_comment({"username": username, "tittle": tittle, "description": description,
                                               "rating": rating, "parent_object": parent_object})
        return success(request=request, message="Комментарий оставлен", link="")
    else:
        return HttpResponse("Invalid data")
