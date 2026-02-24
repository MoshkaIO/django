from django.http import JsonResponse


def index(request):
    return JsonResponse({"name": "Tom", "age": 38, "diff":[1,2,[],[],{},{"123":"rrr"}]})