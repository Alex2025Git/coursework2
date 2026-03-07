import json
import os

from src.work_data import JSONSaver


def test_add_new_vacancy_to_file(data_vacancy):
    test_file = JSONSaver("test.json")

    test_file.add_file_vacancy(data_vacancy[0])

    with open(os.path.join(os.path.dirname(__file__), "..", "data", "test.json"), "r", encoding="utf-8") as file:
        loaded_data = json.load(file)

    assert loaded_data == [
        {
            "name": "Разработчик",
            "alternate_url": "Ссылка не указана",
            "salary": {"from": 50000},
            "snippet": {"responsibility": "Описание отсутствует"},
            "area": {"name": "Город не указан"},
        }
    ]

    os.remove(os.path.join(os.path.dirname(__file__), "..", "data", "test.json"))


def test_remove_vacancy_from_file(data_vacancy):
    test_file = JSONSaver("test.json")

    test_file.add_file_vacancy(data_vacancy[0])
    test_file.add_file_vacancy(data_vacancy[1])

    test_file.delete_file_vacancy(data_vacancy[1])

    with open(os.path.join(os.path.dirname(__file__), "..", "data", "test.json"), "r", encoding="utf-8") as file:
        loaded_data = json.load(file)

    assert loaded_data == [
        {
            "alternate_url": "Ссылка не указана",
            "area": {"name": "Город не указан"},
            "name": "Разработчик",
            "salary": {"from": 50000},
            "snippet": {"responsibility": "Описание отсутствует"},
        }
    ]

    os.remove(os.path.join(os.path.dirname(__file__), "..", "data", "test.json"))
