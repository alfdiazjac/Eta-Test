import requests
from config import GEOAPIFY_API_KEY, GEOAPIFY_URL

def get_geoapify_route(start, end, mode="drive"):
    params = {
        "waypoints": f"{start[0]},{start[1]}|{end[0]},{end[1]}",
        "mode": mode,
        "apiKey": GEOAPIFY_API_KEY
    }
    response = requests.get(GEOAPIFY_URL, params=params)
    response.raise_for_status()
    return response.json()