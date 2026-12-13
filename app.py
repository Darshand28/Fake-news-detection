# ---------------- GNEWS API FUNCTION ----------------

def fetch_news(query, api_key):

    url = "https://gnews.io/api/v4/search"

    params = {
        "q": query,
        "lang": "en",
        "country": "in",
        "max": 10,
        "apikey": api_key
    }

    response = requests.get(
        url,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    return response.json().get("articles", [])
