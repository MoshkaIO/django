from ..models import Page, Object

def find_page(page_name) -> Page:
    is_present = Page.objects.filter(object__name=page_name).exists()
    if is_present:
        print("в наборе есть объекты")
        page = Page.objects.filter(object__name=page_name)[0]
        return page
    else:
        print("объекты в наборе отсутствуют")
        raise Exception("Pv с таким name нету")
    return