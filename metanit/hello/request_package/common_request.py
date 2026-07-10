""" Модуль для обработки общих запросов"""
from django.shortcuts import render

def success(request, message, link):
    """
    Страница с успешным результатом

    Показывает сообщение и дает ссылку для дальнейшего перехода
    :param message: (str) Описание успешного результата
    :param link: (str) Ссылка для дальнейшего перехода
    """
    context = {"header": "Успешно!", "title": "Успешно!", "message_block":
        {"message": message, "link":link}}
    return render(request, "success_page.html", context=context)