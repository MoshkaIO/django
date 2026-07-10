""" Модуль по занесению данных из json в базу данных"""
import os

from . import manufacturer_pv_work
from ..common_package import json_work as js


def run_json_process(base_dir: str, json_filename: str):
    """
    Перебирает содержимое словаря производителей и заносит в базу

    (и manufacturer и pv)
    :param base_dir: (str) Путь к корневой папке
    :param json_filename: (str) Имя json-файла
    """
    json_path = os.path.join(base_dir, "hello", "static", "json", json_filename)

    manufacturer_info_list = js.read_json(json_path)

    for manufacturer_dict in manufacturer_info_list:
        try:
            manufacturer_pv_work.create_manufacturer_with_pv(manufacturer_dict)
        except Exception as e:
            print(f"Ошибка при обработке Manufacturer: {e}")

    return
