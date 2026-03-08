from django.conf import settings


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
            print(analyse_pv_result)

    return

def get_info_md_filename(filename: str):
    base_dir = settings.BASE_DIR
    path = f"{base_dir}/hello/static/md/{filename}.md"
    content = get_file(path)
    result = get_pv_info_list(content)
    return result

def get_file(path: str)-> str:
    """ Возвращает полное содержимое файла в виде строки"""
    with open(path, "r",   encoding="utf-8") as file:
        full_file_content = file.read()
        return full_file_content


def get_pv_info_list(full_content: str) -> list:
    start_content_pos = full_content.find("#####")
    pv_content = full_content[start_content_pos:]

    file_strings = pv_content.split("\n")
    # print(full_file_content)
    result = []
    pv_info_md_list = md_pv_split(pv_content)
    for pv_info_md in pv_info_md_list:
        analyse_pv_result = analyse_pv_content(pv_info_md)
        result.append(analyse_pv_result)
    return result


def md_pv_split(content_str: str):
    """ Разделяет md файл с информацией о pv"""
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


def analyse_pv_content(pv_part: str):
    """
    Анализирует информацию о pv
    :param pv_part (str): Подстрока .md файла с информацией о конкретном pv
    :return:
    """
    pv_part_line_list = pv_part.split("\n")
    result = {}
    pv_header = find_pv_header(pv_part_line_list)
    pv_descr = get_description(pv_part)
    result["header"] = pv_header
    result["description"] = pv_descr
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
    descr_raw_str = descr_raw_str.replace("\n", "")
    descr_raw_str = descr_raw_str.replace("\t", "")
    descr_raw_str = descr_raw_str.replace("Описание:", "")
    return descr_raw_str

def get_description_pos(pv_md_info: str):
    """ Возвращает позицию начала описания в тексте"""
    return pv_md_info.find("Описание:")

def get_rating_pos(pv_info_md: str):
    """ Возвращает позицию рейтинга в тексте"""
    return pv_info_md.find("Оценка:")

if __name__ == "__main__":
    t_1()