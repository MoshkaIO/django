""" Модуль для работы с объектами pv manufacturer"""
from typing import List, Dict, Any

from ..models import Manufacturer, Pv


def find_pv(pv_name: str) -> Pv:
    """
    Проверяет, есть ли pv с таким названием

    :param pv_name: (str)
    :return: (Pv) Найденный Pv
    """
    is_present = Pv.objects.filter(name=pv_name).exists()
    if is_present:
        print("в наборе есть объекты")
        pv = Pv.objects.filter(name=pv_name)[0]
        return pv
    else:
        print("объекты в наборе отсутствуют")
        raise Exception("Pv с таким name нету")


def find_manufacturer_pv_list(manufacturer_name)->list[Pv]:
    """
    Находит список pv от производителя с таким названием

    :param manufacturer_name: (str) Название производителя
    :return: (QuerySet) Список всех pv производителя
    """
    manufacturer = find_manufacturer(manufacturer_name)
    pv_list = manufacturer.pv_set.all()
    return pv_list


def find_pv_with_manufacturer(manufacturer_name: str, pv_name: str) ->Pv | None:
    """
    Находит pv производителя по названию

    :param manufacturer_name: (str) Название производителя
    :param pv_name: (str) Название pv
    :return: (Pv|None) Найденное pv или None
    """
    pv_list = find_manufacturer_pv_list(manufacturer_name)
    for pv_model in pv_list:
        if pv_model.name == pv_name:
            return pv_model
    return None


def find_manufacturer(name) -> Manufacturer:
    """
    Находит производителя по названию

    :param name: (str) Название производителя
    :return: (Manufacturer model)
    """
    is_present = Manufacturer.objects.filter(name=name).exists()
    if is_present:
        manufacturer = Manufacturer.objects.filter(name=name)[0]
        return manufacturer
    else:
        print("объекты в наборе отсутствуют")
        raise Exception("Manufacturer с таким name нету")

def find_all_manufacturers() -> list[Manufacturer]:
    """
    Возвращает список всех существующих производителей

    :return: (QuerySet) Список всех существующих производителей
    """
    return Manufacturer.objects.all()

def make_manufacturers_pv_struct() -> list[dict[str, list[Any] | str]]:
    """
    Составляет структуру из manufacturers и их pv

    Список словарей. Каждый словарь содержит название manufacturer и список его pv
    return: list[dict{str|list[str]}]
    """
    result = []

    manufacturer_list = find_all_manufacturers()

    for manufacturer_model in manufacturer_list:
        manufacturer_pv_list = manufacturer_model.pv_set.all().order_by("name")
        pv_name_list = []
        for pv_model in manufacturer_pv_list:
            pv_name_list.append(pv_model.name)

        pv_name_list.sort()
        result.append({"manufacturer": manufacturer_model.name, "pv_name_list":pv_name_list})

    return result


def create_pv(pv_dict: dict) ->Pv:
    """
    Создает объект pv на основе словаря

    :param pv_dict: (dict{str}) Словарь с информацией о pv
    :return: (Pv) Созданный объект pv
    """
    manufacturer = find_manufacturer(pv_dict["manufacturer"])
    pv = Pv.objects.create(name=pv_dict["header"], description=pv_dict["description"],
                           rating=pv_dict["rating"], image_path=pv_dict["image"], manufacturer=manufacturer)
    return pv


def create_manufacturer_with_pv(manufacturer_with_pv_dict: dict) ->Manufacturer:
    """
    Создает производителя и список его pv

    :param manufacturer_with_pv_dict: (dict{str | dict{str}})
    :return: (Manufacturer) Созданный объект производителя
    """
    manufacturer = create_manufacturer(manufacturer_with_pv_dict)
    manufacturer_pv_dict_list = manufacturer_with_pv_dict.get("info", [])
    for pv_dict in manufacturer_pv_dict_list:
        create_pv(pv_dict)
    return manufacturer

def create_manufacturer(manufacturer_dict: dict)-> Manufacturer:
    """
    Создает объект manufacturer

    :param manufacturer_dict: (dict{str})
    :return: (Manufacturer) Созданный объект производителя
    """
    name=manufacturer_dict["manufacturer"]
    description = manufacturer_dict.get("description", "")
    manufacturer = Manufacturer.objects.create(name=name, description=description)
    return manufacturer