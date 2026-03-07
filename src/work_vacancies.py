import json


class Vacancy:
    """
    Класс работы с вакансиями и сравнение зарплат
    """

    __slots__ = ("__name", "__link", "__salary", "__description", "__area")

    def __init__(self, vacancy):
        self.__name = vacancy["name"] if vacancy["name"] else "Название не указано"
        self.__link = vacancy["alternate_url"] if vacancy["alternate_url"] else "Ссылка не указана"
        self.__salary = vacancy["salary"]["from"] if vacancy["salary"] and vacancy["salary"]["from"] else 0
        self.__description = (
            vacancy["snippet"]["responsibility"]
            if vacancy["snippet"] and vacancy["snippet"]["responsibility"]
            else "Описание отсутствует"
        )
        self.__area = vacancy["area"]["name"] if vacancy["area"] and vacancy["area"]["name"] else "Город не указан"

    @property
    def name(self):
        return self.__name

    @property
    def link(self):
        return self.__link

    @property
    def salary(self):
        return self.__salary

    @property
    def description(self):
        return self.__description

    @property
    def area(self):
        return self.__area

    def __str__(self):
        name = f"Вакансия: {self.name}"
        link = f"Ссылка: {self.link}"
        sal = f"Зарплата: {self.salary}"
        desc = f"Описание: {self.description}"
        area = f"Город: {self.area}"
        return f" {name}, {link}, {sal}, {desc}, {area}"

    def __gt__(self, other):
        return self.salary > other.salary

    def __ge__(self, other):
        return self.salary >= other.salary

    def __lt__(self, other):
        return self.salary < other.salary

    def __le__(self, other):
        return self.salary <= other.salary

    @classmethod
    def add_new_vacancy(cls, vacancy):
        """Создает объект класса Vacancy"""
        return cls(vacancy)
