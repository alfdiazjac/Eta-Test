import requests
from config import ORS_API_KEY, ORS_URL

def get_ors_route(start, end, profile="driving-car"):
    url = ORS_URL.format(profile=profile)
    headers = {"Authorization": ORS_API_KEY}
    body = {
        "coordinates": [
            [start[0], start[1]],
            [end[0], end[1]]
        ]
    }
    response = requests.post(url, json=body, headers=headers)
    response.raise_for_status()
    return response.json()