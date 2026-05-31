# from django.conf import settings
from . import md_work_2 as mw2
from ..common_package import json_work as js
import os


def find_all_md_in_dir(dir_path: str, file_ext: str, do_recurs=True) -> list[str]:
    """
    Ищет все файлы с указанным расширением в папке

    :param dir_path: (str) Путь к папке
    :param file_ext: (str) Расширение файла
    :param do_recurs: (bool) Искать во вложенных папках? (по умолчанию истина)
    :return: (list[str]) Список полных путей к файлам
    """
    file_list = os.listdir(dir_path)
    result = []
    for filename in file_list:
        file_path = os.path.join(dir_path, filename)
        if os.path.isfile(file_path):
            if file_path.endswith(f".{file_ext}"):
                result.append(file_path)
        else:
            recurs_result = find_all_md_in_dir(file_path, file_ext, do_recurs)
            result = result + recurs_result

    return result


def get_full_content(filepath_list: list[str]) -> list[dict]:
    """
    Считывает всё содержимое нескольких файлов

    :param filepath_list: (list[str]) Список полных путей к файлам
    :return: (list[dict]) Список словарей. Словарь с ключами "path" и "content"
    """
    result = []
    for filepath in filepath_list:
        file_content = mw2.get_file(filepath)
        result.append({"path": filepath, "content": file_content})
    return result


def get_full_info(content_dict_list: list[dict])-> list[dict]:
    """
    Извлекает информацию из списка словарей контента

    :param content_dict_list: (list[dict]) Список словарей. Словарь с ключами "path" и "content"
    :return: (list[dict]) Список словарей. Словарь с ключами "path" и "info"
    """
    result = []
    for content_dict in content_dict_list:
        path = content_dict["path"]
        content = content_dict["content"]
        info = mw2.get_pv_info_list(content)
        manufacturer = os.path.basename(path).replace(".md", "")
        mw2.add_manufacturer(info, manufacturer)
        # info["manufacturer"] =
        result.append({"path": path, "manufacturer": manufacturer ,"info": info})
    return result


def run_md_process(base_dir):
    """
    Запуск процесса анализа

    Составляет 2 больших json файла по содержимому хранилища obsidian
    """
    # try:
    #     base_dir = settings.BASE_DIR
    # except Exception as e:
    #     print(e)
    # base_dir = "C:/Users/Mihail/PycharmProjects/django/metanit"
    # path = f"{base_dir}/hello/static/webdav_obs/Pendosaytina`s Obsidian/Увеселительные напитки/"
    path = os.path.join(base_dir,"hello","static","webdav_obs", "Pendosaytina`s Obsidian", "Увеселительные напитки")
    result_list_path = os.path.join(base_dir, "hello", "static", "json", "pv_info_list.json")
    result_dict_path = os.path.join(base_dir, "hello", "static", "json", "pv_info_dict.json")
    md_filepath_list = find_all_md_in_dir(path, "md")
    content_dict_list = get_full_content(md_filepath_list)
    info_dict_list = get_full_info(content_dict_list)
    pv_info_dict = {}
    for info_dict in info_dict_list:
        manufacturer = info_dict["manufacturer"]
        pv_info_dict[manufacturer] = info_dict
        pass
    js.write_json(result_list_path, info_dict_list)
    js.write_json(result_dict_path, pv_info_dict)
    return




if __name__ == "__main__":
    run_md_process("C:/Users/Mihail/PycharmProjects/django/metanit")
