""" Модуль для запуска одноразовых скриптов"""

from hello.scr_module.md_to_json_processor import run_md_process
import os

SECRET_KEY = os.environ["SECRET_KEY"]
print(SECRET_KEY)

run_md_process("C:/Users/Mihail/PycharmProjects/django/metanit")
