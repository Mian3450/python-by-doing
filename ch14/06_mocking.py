# 06_mocking.py
# Mock requests.get and input()
# Run with: pytest 06_mocking.py

from unittest.mock import patch, MagicMock


def get_weather(city):
    import requests
    url = "https://wttr.in/" + city
    params = {"format": "j1"}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    data = resp.json()
    temp = data["current_condition"][0]
    return temp["temp_C"]


@patch("requests.get")
def test_get_weather(mock_get):
    fake_resp = MagicMock()
    fake_resp.json.return_value = {
        "current_condition": [
            {"temp_C": "22"}
        ]
    }
    fake_resp.raise_for_status = MagicMock()
    mock_get.return_value = fake_resp

    result = get_weather("London")

    assert result == "22"
    mock_get.assert_called_once()


# --- Mocking input() ---

def ask_age():
    age = input("Your age: ")
    return int(age)


@patch(
    "builtins.input", return_value="25"
)
def test_ask_age(mock_input):
    assert ask_age() == 25


@patch(
    "builtins.input", return_value="0"
)
def test_ask_age_zero(mock_input):
    assert ask_age() == 0
