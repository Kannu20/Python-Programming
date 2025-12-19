import requests

API_KEY = "abe33024450f40c382a9a713aa41b59e"
BASE_URL = "https://newsapi.org/v2/everything"

def get_news(query):
    if not query.strip():
        print("Empty query not allowed")
        return

    params = {
        "apiKey": API_KEY,
        "q": query,
        "language": "en",
        "pageSize": 5,
        "sortBy": "publishedAt"
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code != 200:
        print("Error fetching news")
        return

    data = response.json()

    if not data.get("articles"):
        print(f"No news found for '{query}'")
        return

    print(f"\nTop news for: {query.upper()}\n")

    for i, article in enumerate(data["articles"], start=1):
        print(f"{i}. {article['title']}")
        print(f"   Source: {article['source']['name']}")
        print(f"   URL: {article['url']}\n")


query = input("What type of news are you interested in? ")
get_news(query)
