""" Модуль для работы с объектами comment"""
from ..models import Comment, Object


def create_comment(comment_dict: dict) -> Comment:
    """
    Создает комментарий на основе словаря

    :param comment_dict: dict{str|int}
    :return: Comment
    """
    object = Object.objects.create(name=comment_dict["tittle"], description=comment_dict["description"])
    parent_object = comment_dict["parent_object"]
    comment = Comment.objects.create(object=object, parent_object=parent_object, username=comment_dict["username"],
                                     rating=comment_dict["rating"])
    return comment


def find_all_comments() -> list[Comment]:
    """ Возвращает все комментарии"""
    return Comment.objects.all()
