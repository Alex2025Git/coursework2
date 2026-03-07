from src.utils import filter_vacancies, get_top_vacancies_by_salary


def test_filter_vacancies(data_utils_filter_vacancies):

    assert filter_vacancies(data_utils_filter_vacancies, "python, тест") == [
        {
            "id вакансии": 0,
            "зарплата от": 10000,
            "название вакансии": "Тест вакансия",
            "описание": "Тестовая документация: умение писать и поддерживать "
            "<highlighttext>python</highlighttext>-кейсы, чек-листы, "
            "сценарии, понимать базовые техники ",
        },
        {
            "id вакансии": 2,
            "зарплата от": 10000,
            "название вакансии": "Тест вакансия",
            "описание": "Тестовая документация: умение писать и поддерживать "
            "<highlighttext>python</highlighttext>-кейсы, чек-листы, "
            "сценарии, понимать базовые техники ",
        },
    ]
    assert filter_vacancies([], "") == []


def test_get_top_vacancies_by_salary(data_utils_top_vacancies):

    assert get_top_vacancies_by_salary(data_utils_top_vacancies, 4) == [
        {"зарплата от": 150000},
        {"зарплата от": 80000},
        {"зарплата от": 30000},
        {"зарплата от": 4},
    ]

    assert get_top_vacancies_by_salary([], 3) == []
