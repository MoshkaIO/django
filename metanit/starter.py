""" Модуль для запуска одноразовых скриптов"""

def md_func():
    from hello.scr_module.md_to_json_processor import run_md_process
    import os

    SECRET_KEY = os.environ["SECRET_KEY"]
    print(SECRET_KEY)

    run_md_process("C:/Users/Mihail/PycharmProjects/django/metanit")

def db_func():
    from hello.models_module import json_to_db_processor

    json_to_db_processor.run_json_process("C:/Users/Mihail/PycharmProjects/django/metanit",
                                          "pv_info_list.json")
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'metanit.settings')
django.setup()
db_func()

