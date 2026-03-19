# Exercise 1: Random Joke
import requests

URL = (
    "https://official-joke-api"
    ".appspot.com/random_joke"
)


def get_joke():
    """Fetch and display a joke."""
    try:
        resp = requests.get(
            URL, timeout=10
        )
        resp.raise_for_status()
        joke = resp.json()
        print(joke["setup"])
        print(f"  {joke['punchline']}")
    except requests.RequestException as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    get_joke()
