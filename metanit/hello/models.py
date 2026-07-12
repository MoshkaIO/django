from django.db import models
from django.contrib.auth.models import AbstractUser


class Object(models.Model):
    name = models.CharField(max_length=128)
    description = models.TextField()
    creation_date = models.DateTimeField(auto_now_add=True)


class Comment(models.Model):
    """
    Модель объекта comment для хранения в базе данных
    """
    object = models.OneToOneField(Object, on_delete=models.CASCADE, primary_key=True,
                                  related_name="comment_object", default=0)
    parent_object = models.OneToOneField(Object, on_delete=models.CASCADE, related_name="comment_parent_object",
                                         default=0)
    username = models.CharField(max_length=64)
    # tittle = models.CharField(max_length=64)
    # description = models.TextField()
    # rating = models.IntegerField()
    rating = models.DecimalField(decimal_places=1, max_digits=2)


class Page(models.Model):
    object = models.OneToOneField(Object, on_delete=models.CASCADE, primary_key=True, default=0)
    content = models.TextField()
    update_date = models.DateTimeField(auto_now=True)


class User(AbstractUser):
    email = models.EmailField(unique=True, null=False, blank=False)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    def __str__(self):
        return self.email


class Person(models.Model):
    object = models.OneToOneField(Object, on_delete=models.CASCADE, primary_key=True, default=0)
    name = models.CharField(max_length=20, default="")
    age = models.IntegerField()


class UserFavourite(models.Model):
    object = models.ForeignKey(Object, on_delete=models.CASCADE, default=0)
    user = models.ForeignKey(User, on_delete=models.CASCADE)


class Manufacturer(models.Model):
    """
     Модель объекта manufacturer для хранения в базе данных
    """
    object = models.OneToOneField(Object, on_delete=models.CASCADE, primary_key=True, default=0)
    # name = models.CharField(max_length=64)
    # description = models.TextField()
    link = models.CharField(max_length=128, default="")


class Pv(models.Model):
    """
     Модель объекта pv для хранения в базе данных
    """
    object = models.OneToOneField(Object, on_delete=models.CASCADE, primary_key=True, default=0)
    # name = models.CharField(max_length=64)
    # description = models.TextField()
    legacy_rating = models.TextField()
    image_path = models.TextField()
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.PROTECT)


class Store(models.Model):
    object = models.OneToOneField(Object, on_delete=models.CASCADE, primary_key=True, default=0)
    address = models.CharField(max_length=128, default="")


class Store_Manufacturer(models.Model):
    object = models.OneToOneField(Object, on_delete=models.CASCADE, primary_key=True, default=0)
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.PROTECT)
    store = models.ForeignKey(Store, on_delete=models.PROTECT)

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
