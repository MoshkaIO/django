from django.shortcuts import render


def index(request):
    data = {"n": 5}
    return render(request, "index.html", context=data)