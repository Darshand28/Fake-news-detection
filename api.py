from api import fetch_news
import requests

import requests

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

    try:
        response = requests.get(
            url,
            params=params,
            timeout=20
        )

        response.raise_for_status()

        data = response.json()

        return data.get("articles", [])

    except requests.exceptions.Timeout:
        raise Exception("News API request timed out.")

    except requests.exceptions.HTTPError:
        raise Exception(
            f"News API returned an error: {response.status_code}"
        )

    except requests.exceptions.RequestException as error:
        raise Exception(f"Unable to connect to news API: {error}")
