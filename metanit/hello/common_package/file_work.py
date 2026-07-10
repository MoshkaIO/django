""" Модуль для работы с файлами (в общем виле)"""

def get_file(path: str) -> str:
    """
    Возвращает полное содержимое файла в виде строки

    :param path: (str) Путь к файлу
    :return: (str) Содержимое файла в виде строки
    """
    with open(path, "r", encoding="utf-8") as file:
        full_file_content = file.read()
        return full_file_content