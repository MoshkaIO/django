""" Модуль для работы с объектами comment"""
from ..models import Comment, Object
from ..forms import CommentForm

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


def find_comments_of_object(object : Object):
    comments = object.comment_parent_object.all()
    return comments


def get_comment_form():
    """ Возвращает форму для создания объекта comment"""
    return CommentForm
