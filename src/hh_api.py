from abc import ABC, abstractmethod
from typing import Any, List, Union

import requests

from src.utils import get_logging

logger_api = get_logging(__file__)


class BaseHeadHunterAPI(ABC):
    """
    Абстрактный родительский класс для подключения по API
    """

    @abstractmethod
    def __connect_api(self):
        pass

    @abstractmethod
    def get_vacancies(self, keyword):
        pass


class HeadHunterAPI(BaseHeadHunterAPI, ABC):
    """
    Класс для работы с API HeadHunter
    Класс BaseHeadHunterAPI является родительским классом
    """

    def __init__(self):
        logger_api.info("Инициализация данных для подключения")
        self.__url = "https://api.hh.ru/vacancies"
        self.__headers = {"User-Agent": "HH-User-Agent"}
        self.__params = {"text": "", "page": 0, "per_page": 100}
        self.__vacancies = []
        # super().__init__(self,file_worker)
        # self.validate_vacancies = []

    def _BaseHeadHunterAPI__connect_api(self):
        """
        Функция для получения вакансий по заданному слову.
        Приводит полученный список к нужному виду.
        """
        logger_api.info("Запуск функция connect_api")
        while self.__params.get("page") != 2:
            try:
                logger_api.info("Отправка GET-запроса")
                response = requests.get(self.__url, headers=self.__headers, params=self.__params)
            except Exception as e:
                logger_api.error(f"Произошла ошибка при выполнении GET-запроса: {e}")
                print(f"Произошла ошибка {e}")
                return False
            else:
                status_code = response.status_code

                if status_code == 200:
                    logger_api.info(f"Данные получены: {status_code}")
                    vacancies = response.json()["items"]
                    self.__vacancies.extend(vacancies)
                    self.__params["page"] += 1
                    return True
                else:
                    # logger_utils.error(f"Ошибка при обработке запроса {status_code, response.text}")
                    logger_api.error(f"Ошибка при получении данных: {status_code}")
                    print("Error:", status_code, response.text)
                    return False
        return False

    def get_vacancies(self, keyword) -> Union[str, list[Any]]:
        self.__params["text"] = keyword
        # Подключаемся к api
        if not self._BaseHeadHunterAPI__connect_api():
            return "Ошибка при подключении к сервису"
        # Возвращает список вакансий
        return self.__vacancies


# if __name__ == "__main__":
#     hh = HeadHunterAPI()
#     hh_vacancies = hh.get_vacancies("Python")
#     print(hh_vacancies)
