import os.path

from django.utils.lorem_ipsum import paragraph

try:
    from django.conf import settings
except Exception:
    pass

from ..common_package import json_work as jw


def t_1():
    # path = "metanit/hello/static/md/Double Tree.md"
    path = "../static/md/Double Tree.md"
    with open(path, "r",   encoding="utf-8") as file:
        full_file_content = file.read()
        start_content_pos = full_file_content.find("#####")
        pv_content = full_file_content[start_content_pos:]

        file_strings = pv_content.split("\n")
        # print(full_file_content)
        pv_info_md_list = md_pv_split(pv_content)
        for pv_info_md in pv_info_md_list:
            analyse_pv_result = analyse_pv_content(pv_info_md)
            # print(analyse_pv_result)

    return


def get_manufacturer_info(manufacturer_name: str):
    """
    Возвращает структуру с информацией о производителе
    :param manufacturer_name: (str) Название производителя
    :return:
    """
    return get_info_md_filename(manufacturer_name)


def get_manufacturer_markdown(manufacturer_name: str):
    """ Возвращает markdown текст для производителя"""
    base_dir = settings.BASE_DIR
    path = f"{base_dir}/hello/static/webdav_obs/Pendosaytina`s Obsidian/Увеселительные напитки/{manufacturer_name}.md"
    markdown_str = get_file(path)
    markdown_str = markdown_str.replace("\n", "<br>")
    return markdown_str

def get_info_md_filename(filename: str):
    """Получает всю информацию из файла md с таким именем"""
    base_dir = settings.BASE_DIR
    path = f"{base_dir}/hello/static/webdav_obs/Pendosaytina`s Obsidian/Увеселительные напитки/{filename}.md"
    json_content = get_full_json_dict()
    # content = get_file(path)
    # result = get_pv_info_list(content)
    result = json_content[filename]["info"]
    return result

def get_link_struct():
    """ Составляет структуру из всех производителей и их pv"""
    result_list = []
    json_content = get_full_json_dict()
    for manufacturer in json_content.keys():
        manufacturer_dict = json_content[manufacturer]
        pv_list = manufacturer_dict["info"]
        pv_name_list = []
        for pv in pv_list:
            pv_name_list.append(pv["header"])
        result_list.append({"manufacturer": manufacturer, "pv_name_list":pv_name_list})

    return result_list


def get_full_json_dict() -> dict:
    """ Просто грузит из готового файлика всю инфу обо всех pv и производителях"""
    base_dir = settings.BASE_DIR
    json_file_path = os.path.join(base_dir, "hello", "static", "json", "pv_info_dict.json")
    json_content = jw.read_json(json_file_path)
    return json_content


def get_file(path: str)-> str:
    """ Возвращает полное содержимое файла в виде строки"""
    with open(path, "r",   encoding="utf-8") as file:
        full_file_content = file.read()
        return full_file_content

def add_manufacturer(dict_list: list[dict], manufacturer: str):
    """
    Добавляет поле "производитель" в словари списке

    :param dict_list: (list[dict]) Список словарей. Любых.
    :param manufacturer: (str) Название производителя
    """
    for some_dict in dict_list:
        some_dict["manufacturer"] = manufacturer
    return



def get_pv_info_list(full_content: str) -> list:
    """
    Собирает всю информацию о всех pv в тексте markdown

    :param full_content (str): Текст с информацией о нескольких pv
    :return (list[dict{str}]: Собранная информация о pv
    """
    start_content_pos = full_content.find("#####")
    pv_content = full_content[start_content_pos:]

    # file_strings = pv_content.split("\n")
    # print(full_file_content)
    result = []
    pv_info_md_list = md_pv_split(pv_content)
    for pv_info_md in pv_info_md_list:
        analyse_pv_result = analyse_pv_content(pv_info_md)
        result.append(analyse_pv_result)
    return result


def md_pv_split(content_str: str) -> list:
    """ Разделяет md текст с информацией о pv на участки"""
    pv_part_list = content_str.split("#####")
    clear_empty_in_list(pv_part_list)
    repaired_pv_part_list = []
    for pv_part in pv_part_list:
        repaired_pv_part = f"#####{pv_part}"
        repaired_pv_part_list.append(repaired_pv_part)
    return repaired_pv_part_list


def clear_empty_in_list(str_list: list):
    """ Удаляет пустые строки из списка"""
    for str in list(str_list):
        if str =="" or str is None:
            str_list.remove(str)


def analyse_pv_content(pv_part: str) -> dict:
    """
    Собирает информацию о конкретном pv
    :param pv_part (str): Подстрока .md файла с информацией о конкретном pv
    :return (dict{str}): Собранная о pv информация
    """
    pv_part_line_list = pv_part.split("\n")
    result = {}
    pv_header = find_pv_header(pv_part_line_list)
    pv_descr = get_description(pv_part)
    pv_rating = get_rating(pv_part)
    pv_image = get_image(pv_part)

    pv_descr = replace_markdown_links(pv_descr)

    result["header"] = pv_header
    result["description"] = pv_descr
    result["rating"] = pv_rating
    result["image"] = pv_image
    return result

def find_pv_header(pv_part_line_list: list[str]):
    """ Ищет заголовок pv в куске md файла"""
    # TODO переделать в более общий вид (работа с заголовком уровня 5 и т.п.)
    result = None

    for pv_part_line in pv_part_line_list:
        header_pos = pv_part_line.find("#####")
        if header_pos != -1:
            result = pv_part_line[header_pos:]
            result = result.replace("\n", "")
            result = result.replace("#####", "")
            result = result.strip()
    return result

def get_description(pv_md_info: str):
    """ Возвращает описание pv"""
    descr_position = get_description_pos(pv_md_info)
    rating_position = get_rating_pos(pv_md_info)
    descr_raw_str = pv_md_info[descr_position:rating_position]
    last_enter_pos = descr_raw_str.rfind("\n")
    descr_raw_str = descr_raw_str[:last_enter_pos]
    descr_raw_str = descr_raw_str.replace("\n", " ")
    descr_raw_str = descr_raw_str.replace("\t", " ")
    descr_raw_str = descr_raw_str.replace("  ", " ")
    descr_raw_str = descr_raw_str.replace("Описание:", "")
    return descr_raw_str

def get_rating(pv_info_md: str) -> str:
    """
    Извлекает информацию о рейтинге pv
    :param pv_info_md (str): Текст с информацией о pv в формате md
    :return (str): Рейтинг pv
    """
    rating_pos = get_rating_pos(pv_info_md)
    photo_pos = get_photo_pos(pv_info_md)
    rating_raw_str = pv_info_md[rating_pos: photo_pos]
    rating_raw_str = rating_raw_str.replace("Оценка:", "")
    last_enter_pos = rating_raw_str.rfind("\n")
    rating_raw_str = rating_raw_str[:last_enter_pos]
    # print(rating_raw_str)
    rating_str = rating_raw_str
    return rating_str

def get_image(pv_info_md: str) -> str:
    photo_pos = get_photo_pos(pv_info_md)
    photo_raw_str = pv_info_md[photo_pos:]
    image_name = get_content_of_link(photo_raw_str)
    image_name =f"webdav_obs/Pendosaytina`s Obsidian/img/{image_name}"
    # print(image_name)
    return image_name

def get_content_of_link(str_md):
    link_pos = str_md.find("[[")
    link_end_pos=str_md.find("]]")
    link_content = str_md[link_pos:link_end_pos]
    link_content = link_content.replace("[[", "")
    return link_content

def get_description_pos(pv_md_info: str):
    """ Возвращает позицию начала описания в тексте"""
    return pv_md_info.find("Описание:")

def get_rating_pos(pv_info_md: str):
    """ Возвращает позицию рейтинга в тексте"""
    return pv_info_md.find("Оценка:")

def get_photo_pos(pv_info_md: str) -> int:
    """ Возвращает позицию фотографии в тексте"""
    return pv_info_md.find("Фото:")


def replace_markdown_links(markdown_str: str, base_link="pv_info")->str:
    """ Заменяет ссылки markdown на html"""
    while "[[" in markdown_str:
        begin_pos = markdown_str.find("[[")
        end_pos = markdown_str.find("]]")
        content = markdown_str[begin_pos+2:end_pos]
        markdown_link = markdown_str[begin_pos:end_pos+2]
        part_list = content.split("#")
        if len(part_list)==1:
            if "|" in part_list[0]:
                parts_lvl2 = part_list[0].split("|")
                page_str = parts_lvl2[0]
                text = parts_lvl2[1]
                link = f"<a href=\"/{base_link}/{page_str}/\">{text}</a>"
            else:
                link = f"<a href=\"/{base_link}/{part_list[0]}/\">{part_list[0]}</a>"
        elif len(part_list)==2:
            if "|" in part_list[1]:
                parts_lvl2 = part_list[1].split("|")
                header = parts_lvl2[0]
                text = parts_lvl2[1]
                link = f"<a href=\"/{base_link}/{part_list[0]}/{header}/\">{text}</a>"
            else:
                link = f"<a href=\"/{base_link}/{part_list[0]}/{part_list[1]}/\">{part_list[1]}</a>"
        else:
            link=""

        markdown_str = markdown_str.replace(markdown_link, link)

    return markdown_str


if __name__ == "__main__":
    t_1()