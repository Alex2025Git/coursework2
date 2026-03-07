from pytest import fixture

from src.work_vacancies import Vacancy


@fixture()
def data_vacancy():
    return [
        Vacancy(
            {
                "id": "1",
                "name": "Разработчик",
                "alternate_url": None,
                "salary": {"from": 50000},
                "snippet": None,
                "area": None,
            }
        ),
        Vacancy(
            {
                "id": "2",
                "name": "Тестировщик",
                "alternate_url": None,
                "salary": {"from": 30000},
                "snippet": None,
                "area": None,
            }
        ),
        Vacancy(
            {
                "id": "3",
                "name": "Рыбак",
                "alternate_url": None,
                "salary": {"from": 10000},
                "snippet": None,
                "area": None,
            }
        ),
    ]


@fixture()
def data_utils_filter_vacancies():

    return [
        {
            "id": 0,
            "name": "Тест вакансия",
            "salary": {"from": 10000},
            "snippet": {
                "requirement": "Тестовая документация: умение писать и поддерживать <highlighttext>python</highlighttext>-кейсы, чек-листы, сценарии, понимать базовые техники "
            },
        },
        {
            "id": 1,
            "name": "Тест вакансия",
            "salary": {"from": 10000},
            "snippet": {
                "requirement": "Тестовая документация: умение писать и поддерживать <highlighttext>С#</highlighttext>-кейсы, чек-листы, сценарии, понимать базовые техники "
            },
        },
        {
            "id": 2,
            "name": "Тест вакансия",
            "salary": {"from": 10000},
            "snippet": {
                "requirement": "Тестовая документация: умение писать и поддерживать <highlighttext>python</highlighttext>-кейсы, чек-листы, сценарии, понимать базовые техники "
            },
        },
        {
            "id": 3,
            "name": "Тест вакансия",
            "salary": {"from": 10000},
            "snippet": {
                "requirement": "Тестовая документация: умение писать и поддерживать <highlighttext>C#</highlighttext>-кейсы, чек-листы, сценарии, понимать базовые техники "
            },
        },
        {
            "id": 4,
            "name": "Тест вакансия",
            "salary": {"from": 10000},
            "snippet": {
                "requirement": "Тестовая документация: умение писать и поддерживать <highlighttext>1С_программист</highlighttext>-кейсы, чек-листы, сценарии, понимать базовые техники "
            },
        },
    ]


@fixture()
def data_utils_top_vacancies():
    return [
        {"зарплата от": 30000},
        {"зарплата от": 4},
        {"зарплата от": 2},
        {"зарплата от": 80000},
        {"зарплата от": 150000},
    ]
