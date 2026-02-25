from django.shortcuts import render


def index(request):
    return render(request, "index.html", context={"person": Person("Tom")})


class Person:

    def __init__(self, name):
        self.name = name  # имя человека