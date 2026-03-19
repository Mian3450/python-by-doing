# Exercise 6: GitHub Explorer Extended
import csv
import requests

API = "https://api.github.com"


def search_repos(topic, limit=5):
    """Search repos by topic."""
    url = f"{API}/search/repositories"
    params = {
        "q": f"topic:{topic}",
        "sort": "stars",
        "per_page": limit,
    }
    resp = requests.get(
        url, params=params,
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json()["items"]


def compare_users(user1, user2):
    """Compare two GitHub users."""
    users = []
    for name in [user1, user2]:
        url = f"{API}/users/{name}"
        resp = requests.get(
            url, timeout=10
        )
        resp.raise_for_status()
        users.append(resp.json())

    print(
        f"{'':15}"
        f"{user1:>15}"
        f"{user2:>15}"
    )
    fields = [
        ("Repos", "public_repos"),
        ("Followers", "followers"),
        ("Following", "following"),
    ]
    for label, key in fields:
        v1 = users[0].get(key, 0)
        v2 = users[1].get(key, 0)
        print(
            f"{label:<15}"
            f"{v1:>15}"
            f"{v2:>15}"
        )


def save_repos_csv(repos, path):
    """Save repo list to CSV."""
    fields = [
        "name", "stars",
        "language", "url",
    ]
    with open(
        path, "w",
        encoding="utf-8",
        newline="",
    ) as f:
        w = csv.DictWriter(
            f, fieldnames=fields
        )
        w.writeheader()
        for r in repos:
            w.writerow({
                "name": r["name"],
                "stars": (
                    r["stargazers_count"]
                ),
                "language": r.get(
                    "language", ""
                ),
                "url": r["html_url"],
            })
    print(f"Saved to {path}")


# Demo
if __name__ == "__main__":
    print("--- Topic: python ---")
    repos = search_repos("python", 3)
    for r in repos:
        stars = r["stargazers_count"]
        print(
            f"  {r['name']}: "
            f"{stars} stars"
        )
    save_repos_csv(
        repos, "python_repos.csv"
    )
