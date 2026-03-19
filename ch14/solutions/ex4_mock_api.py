# Exercise 4 Solution: Mock an API
# Run with: pytest ex4_mock_api.py

from unittest.mock import patch, MagicMock


def get_user(user_id):
    import requests
    url = (
        "https://api.example.com"
        f"/users/{user_id}"
    )
    resp = requests.get(url)
    resp.raise_for_status()
    data = resp.json()
    return data["name"]


@patch("requests.get")
def test_get_user_name(mock_get):
    fake_resp = MagicMock()
    fake_resp.json.return_value = {
        "id": 1,
        "name": "Alice Smith",
        "email": "alice@example.com",
    }
    fake_resp.raise_for_status = MagicMock()
    mock_get.return_value = fake_resp

    result = get_user(1)

    assert result == "Alice Smith"
    mock_get.assert_called_once()


@patch("requests.get")
def test_get_user_url(mock_get):
    fake_resp = MagicMock()
    fake_resp.json.return_value = {
        "id": 42,
        "name": "Bob",
    }
    fake_resp.raise_for_status = MagicMock()
    mock_get.return_value = fake_resp

    get_user(42)

    called_url = mock_get.call_args[0][0]
    assert "42" in called_url


@patch("requests.get")
def test_get_user_error(mock_get):
    fake_resp = MagicMock()
    fake_resp.raise_for_status.side_effect = (
        Exception("404 Not Found")
    )
    mock_get.return_value = fake_resp

    try:
        get_user(999)
        assert False, "Should have raised"
    except Exception as e:
        assert "404" in str(e)
