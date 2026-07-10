from django.db import models


class Person(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField()


class Manufacturer(models.Model):
    """
     Модель объекта manufacturer для хранения в базе данных
    """
    name = models.CharField(max_length=64)
    description = models.TextField()


class Pv(models.Model):
    """
     Модель объекта pv для хранения в базе данных
    """
    name = models.CharField(max_length=64)
    description = models.TextField()
    rating = models.TextField()
    image_path = models.TextField()
    manufacturer = models.ForeignKey(Manufacturer, on_delete = models.PROTECT)

class Comment(models.Model):
    """
    Модель объекта comment для хранения в базе данных
    """
    username = models.CharField(max_length=64)
    tittle = models.CharField(max_length=64)
    description = models.TextField()
    rating = models.IntegerField()


# class ratingChoise(models.Model):
#     # name = models.CharField(max_length=55)
#     TYPE_SELECT = (
#         ('0', '0'),
#         ('1', '1'),
#         ('2', '2'),
#         ('3', '3'),
#         ('4', '4'),
#         ('5', '5'),
#     )
#     gender = models.CharField(max_length=11, choices=TYPE_SELECT)