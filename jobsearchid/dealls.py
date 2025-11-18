import requests

url = "https://api.sejutacita.id/v1/explore-job/job"

headers = {
    "x-client-app-name": "Deall-Talent-Web",
    "x-client-app-version": "2.49.16",
    "user-agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0"
    )
}

def search(
    query: str, page: int = 1, limit: int = 18, sort_param: str = "mostRelevant", sort_by: str = "asc"
):
    params = {
        "page": str(page),
        "sortParam": sort_param,
        "sortBy": sort_by,
        "search": query,
        "boostTheBoostedJob": "true",
        "published": "true",
        "limit": str(limit),
        "status": "active",
    }

    resp = requests.get(url, params=params, headers=headers)
    resp.raise_for_status()
    return resp.json()
