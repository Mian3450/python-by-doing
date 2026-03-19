# GitHub User Explorer
import requests

API = "https://api.github.com"


def get_user(username):
    """Fetch GitHub user info."""
    url = f"{API}/users/{username}"
    resp = requests.get(
        url, timeout=10
    )
    resp.raise_for_status()
    return resp.json()


def get_repos(username, limit=5):
    """Fetch user's public repos."""
    url = (
        f"{API}/users/"
        f"{username}/repos"
    )
    params = {
        "sort": "updated",
        "per_page": limit,
    }
    resp = requests.get(
        url, params=params,
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json()


def show_profile(username):
    """Display GitHub profile."""
    try:
        user = get_user(username)
    except requests.HTTPError:
        print(f"{username}: not found")
        return

    print(f"--- {user['login']} ---")
    name = user.get("name", "")
    if name:
        print(f"Name: {name}")
    bio = user.get("bio", "")
    if bio:
        print(f"Bio: {bio}")
    print(
        f"Repos: "
        f"{user['public_repos']}"
    )
    print(
        f"Followers: "
        f"{user['followers']}"
    )

    repos = get_repos(username)
    if repos:
        print("\nRecent repos:")
    for r in repos:
        stars = r["stargazers_count"]
        lang = r.get("language", "?")
        print(
            f"  {r['name']}"
            f" ({lang}, "
            f"{stars} stars)"
        )


if __name__ == "__main__":
    show_profile("python")
