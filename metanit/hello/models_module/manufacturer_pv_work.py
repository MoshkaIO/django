from ..models import Manufacturer, Pv


def find_pv(name):
    is_present = Pv.objects.filter(name=name).exists()
    if is_present:
        print("в наборе есть объекты")
        pv = Pv.objects.filter(name=name)[0]
        return
    else:
        print("объекты в наборе отсутствуют")
        raise Exception("Pv с таким name нету")


def find_manufacturer_pv_list(manufacturer_name):
    """
    Находит список pv от производителя с таким названием

    :param manufacturer_name: (str) Название производителя
    :return: (QuerySet) Список всех pv производителя
    """
    manufacturer = find_manufacturer(manufacturer_name)
    pv_list = manufacturer.pv_set.all()
    return pv_list


def find_pv_with_manufacturer(manufacturer_name, pv_name):
    """
    Находит pv производителя по названию
    :param manufacturer_name: (str) Название производителя
    :param pv_name: (str) Название pv
    :return: (Pv model)
    """
    pv_list = find_manufacturer_pv_list(manufacturer_name)
    for pv_model in pv_list:
        if pv_model.name == pv_name:
            return pv_model
    return None


def find_manufacturer(name):
    """
    Находит производителя по названию

    :param name: (str) Название производителя
    :return: (Manufacturer model)
    """
    is_present = Manufacturer.objects.filter(name=name).exists()
    if is_present:
        # print("в наборе есть объекты")
        manufacturer = Manufacturer.objects.filter(name=name)[0]
        return manufacturer
    else:
        print("объекты в наборе отсутствуют")
        raise Exception("Manufacturer с таким name нету")


def create_pv(pv_dict: dict):
    """
    Создает запись pv на основе словаря
    :param pv_dict: (dict{str}) Словарь с информацией о pv
    :return:
    """
    manufacturer = find_manufacturer(pv_dict["manufacturer"])
    pv = Pv.objects.create(name=pv_dict["header"], description=pv_dict["description"],
                           rating=pv_dict["rating"], image_path=pv_dict["image"], manufacturer=manufacturer)
    return pv


def create_manufacturer(manufacturer_dict: dict):
    manufacturer = Manufacturer.objects.create(name=manufacturer_dict["manufacturer"], description="")
    manufacturer_pv_list = manufacturer_dict["info"]
    for pv_dict in manufacturer_pv_list:
        create_pv(pv_dict)
    return manufacturer
