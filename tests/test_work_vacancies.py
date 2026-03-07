from src.work_vacancies import Vacancy


def test_vacancy_init(data_vacancy):
    vacancy = data_vacancy[0]

    assert vacancy.name == "Разработчик"
    assert vacancy.salary == 50000
    assert vacancy.link == "Ссылка не указана"
    assert vacancy.description == "Описание отсутствует"
    assert vacancy.area == "Город не указан"


def test_vacancy_init_no_salary(data_vacancy):
    vacancy = data_vacancy[1]

    assert vacancy.salary == 30000


def test_comparison_methods(data_vacancy):
    vac1 = data_vacancy[0]
    vac2 = data_vacancy[1]
    vac3 = data_vacancy[2]

    assert vac1.__lt__(vac2) == False
    assert vac1.__lt__(vac3) == False
    assert vac3.__ge__(vac1) == False
    assert vac2.__ge__(vac1) == False
    assert vac3.__le__(vac1) == True
    assert vac1.__le__(vac3) == False
    assert vac1.__gt__(vac3) == True
    assert vac2.__gt__(vac3) == True


def test_class_method_created_vacancy():
    vacancy = Vacancy.add_new_vacancy(
        {
            "name": "Бортпроводница",
            "salary": None,
            "alternate_url": "https://hh.ru/vacancy/rybak99",
            "area": {
                "name": "«MY FREIGHT» LLC",
            },
            "snippet": {
                "responsibility": "Образование: среднее специальное, высшее. Обязательное владение русским и английским языками. Готовность работать."
            },
        }
    )

    assert vacancy.name == "Бортпроводница"
    assert vacancy.salary == 0
    assert vacancy.link == "https://hh.ru/vacancy/rybak99"
    assert vacancy.area == "«MY FREIGHT» LLC"
    assert (
        vacancy.description
        == "Образование: среднее специальное, высшее. Обязательное\
 владение русским и английским языками. Готовность работать."
    )
