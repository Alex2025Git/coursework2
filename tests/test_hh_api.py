from unittest.mock import Mock, patch

from src.hh_api import HeadHunterAPI


@patch("requests.get")
def test_api_200(mock_get):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"items": [{"тест": "тест"}]}
    mock_get.return_value = mock_response

    assert HeadHunterAPI()._BaseHeadHunterAPI__connect_api() == True


@patch("requests.get")
def test_api_404(mock_get):
    mock_response = Mock()
    mock_response.status_code = 404

    mock_get.return_value = mock_response

    assert HeadHunterAPI()._BaseHeadHunterAPI__connect_api() == False


@patch("requests.get")
def test_get_api_hh(mock_get):
    test_data = {"items": [{"id": "1", "test_info": "test"}]}
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = test_data

    mock_get.return_value = mock_response

    assert HeadHunterAPI().get_vacancies("Тестирование") == list(test_data["items"])
