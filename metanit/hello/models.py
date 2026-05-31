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
