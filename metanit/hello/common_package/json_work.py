"""
Модуль работы с JSON

Модуль предоставляет функции для работы с форматом JSON
"""

import json


def read_json(json_file_path: str):
    """
        Считывает файл JSON в структуру из словарей, списков и т.п. в соответствии с содержимым

            :param json_file_path (str): Путь к файлу
            :return (???): Содержимое файла
        """
    f = open(json_file_path, 'r', encoding="utf-8")  # дополнительно обозначил кодировку, т.к. json выдает cp-1251
    smth = json.load(f)
    return smth


def write_json(json_file_path: str, smth_to_json):
    """
    Записывает нечто в текстовый файл в формате JSON

    :param json_file_path (str): Путь к файлу JSON
    :param smth_to_json (???): Объект для записи в файл
    """
    smth_json = json.dumps(smth_to_json, indent=4, ensure_ascii=False)
    with open(json_file_path, 'w', encoding='utf-8') as f:
        f.write(smth_json)
    return


def read_json_filepath_list(json_filepath_list: list[str]) -> list:
    """
    Считывает список файлов формата JSON

    :param json_filepath_list (list[str]): Список полных путей
    :return (list[?]): Список структур, содержащихся в файлах
    """
    result = []
    for filepath in json_filepath_list:
        file_content = read_json(filepath)
        result.append(file_content)
    return result
