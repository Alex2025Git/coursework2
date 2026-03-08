from src.hh_api import HeadHunterAPI
from src.utils import filter_vacancies, get_top_vacancies_by_salary
from src.work_data import JSONSaver
from src.work_vacancies import Vacancy


def main():
    list_stage = [
        'Поиск вакансий "HeadHunter". Добро пожаловать!',
        "Осуществялем поиск...",
        "Формируем...",
        "Готово!",
        "",
    ]
    print(list_stage[0])
    search_query = input("Введите вакансию для поиска. \nВвод: ")
    print(list_stage[1])
    # Создание экземпляра класса для работы с API сайтов с вакансиями
    hh_api = HeadHunterAPI()
    # Получение вакансий с hh.ru в формате JSON
    vacancies_from_hh = hh_api.get_vacancies(search_query)
    print(list_stage[2])
    separated_vacancies = [Vacancy.add_new_vacancy(vacancy) for vacancy in vacancies_from_hh]
    file_name = input("Укажите название файла для сохранения результата. \nВвод: ")
    json_save = JSONSaver(file_name + ".json")

    for vacancy in separated_vacancies:
        json_save.add_file_vacancy(vacancy)
    print(f'Вакансии сохранены в файл "{file_name}"')

    while True:
        query_for_filtering = input("Нужно отфильтровать данные? (Да\Нет) \nВвод: ").lower()

        if query_for_filtering not in ["да", "нет"]:
            continue
        else:
            break

    if query_for_filtering == "нет":
        return "Завершение работы"
    else:
        filter_words = input("Введите слова через запятую, для поиска вакансий. \nВвод: ")
        filter_list_vacancies = filter_vacancies(vacancies_from_hh, filter_words)

        if not filter_list_vacancies:
            return "Таких вакансий не найдено"

        for elem in filter_list_vacancies:
            print(elem)

        top_salary = int(input("Введите число для вывода топ N вакансий по зарплате. \nВвод: "))

        for elem in get_top_vacancies_by_salary(filter_list_vacancies, top_salary):
            print(elem)

        return "Завершение работы"


if __name__ == "__main__":
    main()
