from django.http import HttpResponse


def index(request):
    return HttpResponse("Главная Hello django/hello")

def about(request):
    return HttpResponse("О сайте")

def contact(request):
    return HttpResponse("Контакты")