import requests

API_KEY = "hebousairof"

def search_artwork(query):
    url = "https://api.europeana.eu/record/v2/search.json"
    params = {
        "query": query,
        "wskey": API_KEY,
        "rows": 10
    }
    response = requests.get(url, params=params)
    return response.json()



