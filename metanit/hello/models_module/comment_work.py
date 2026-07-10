""" Модуль для работы с объектами comment"""
from ..models import Comment


def create_comment(comment_dict: dict)-> Comment:
    """
    Создает комментарий на основе словаря

    :param comment_dict: dict{str|int}
    :return: Comment
    """
    comment = Comment.objects.create(username=comment_dict["username"], tittle=comment_dict["tittle"],
                                     description = comment_dict["description"], rating = comment_dict["rating"])
    return comment


def find_all_comments() -> list[Comment]:
    """ Возвращает все комментарии"""
    return Comment.objects.all()