import json
import os
from abc import ABC, abstractmethod
from typing import Any, List

from src.utils import get_current_dir_file
from src.work_vacancies import Vacancy


class Worker(ABC):
    """
    Абстрактный родительский класс для чтения и записи файла
    """

    @abstractmethod
    def read_file(self):
        pass

    @abstractmethod
    def add_file_vacancy(self, vacancy):
        pass

    @abstractmethod
    def delete_file_vacancy(self):
        pass


class JSONSaver(Worker):
    """
    Класс для чтения из файла, записи в файл списка вакансий
    Класс Worker является родительским классом
    """

    filename_value = get_current_dir_file("logs", "vacancies.json", __file__)

    def __init__(self, file_name=filename_value):
        self.__file_name = file_name
        self.__file_path = os.path.join(os.path.dirname(__file__), "..", "data", file_name)

        try:
            with open(self.__file_path, "w", encoding="utf-8") as file:
                json.dump([], file, indent=4)
        except FileNotFoundError:
            print("Ошибка при создании файла")

    @property
    def read_file(self) -> Any:
        """Получает информацию о вакансиях из файла json"""

        try:
            with open(self.__file_path, "r", encoding="utf-8") as file:
                result = json.load(file)
        except FileNotFoundError:
            return f"При чтении файла произошла ошибка. Файл по пути {self.__file_path} не найдет"

        return result

    def add_file_vacancy(self, new_vacancy):
        """Метод, добавляющий и записывающий вакансию в файл"""
        vacancies_list = self.read_file
        salary = 0
        if not new_vacancy.salary is None:
            salary = new_vacancy.salary

        new_vacancy_dict = {
            "name": new_vacancy.name,
            "alternate_url": new_vacancy.link,
            "salary": {"from": salary},
            "snippet": {"responsibility": new_vacancy.description},
            "area": {"name": new_vacancy.area},
        }

        if new_vacancy_dict not in vacancies_list:
            vacancies_list.append(new_vacancy_dict)

        try:
            with open(self.__file_path, "w", encoding="utf-8") as file:
                json.dump(vacancies_list, file, ensure_ascii=False, indent=4)
        except FileNotFoundError:
            return f"При добавлении информации произошла ошибка. Файл по пути {self.__file_path} не найдет"

    def delete_file_vacancy(self, vacancy: Vacancy):
        """Удаляет вакансию из файла json"""
        vacancy_info = {
            "name": vacancy.name,
            "alternate_url": vacancy.link,
            "salary": {"from": vacancy.salary},
            "snippet": {"responsibility": vacancy.description},
            "area": {"name": vacancy.area},
        }

        data = self.read_file

        if vacancy_info in data:
            data.remove(vacancy_info)

        try:
            with open(self.__file_path, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
        except FileNotFoundError:
            return f"При удалении информации произошла ошибка. Файл по пути {self.__file_path} не найдет"
