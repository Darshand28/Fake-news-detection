
import requests

def fetch_news(query, api_key):
    url = "https://gnews.io/api/v4/search"

    params = {
        "q": query,
        "lang": "en",
        "max": 10,
        "apikey": api_key
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        return data.get("articles", [])

    except requests.RequestException as e:
        print("News API error:", e)
        return []
