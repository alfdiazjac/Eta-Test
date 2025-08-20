import requests

# API KEYS
GEOAPIFY_API_KEY = "eea07d046ed54805a870ec0c968b90a9"
ORS_API_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6Ijk4MTE0ZTI5MzBhNzRmOThiMzRlZDA3YzhmYzM4ZjA3IiwiaCI6Im11cm11cjY0In0="

# Example coordinates: (latitude, longitude)
start = (50.96209827745463, 4.414458883409225)    # Brussels
end = (50.429137079078345, 5.00088081232559)      # Namur

def get_geoapify_route(start, end, mode="drive"):
    url = f"https://api.geoapify.com/v1/routing"
    params = {
        "waypoints": f"{start[0]},{start[1]}|{end[0]},{end[1]}",
        "mode": mode,
        "apiKey": GEOAPIFY_API_KEY
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()

def get_ors_route(start, end, profile="driving-car"):
    url = f"https://api.openrouteservice.org/v2/directions/{profile}/geojson"
    headers = {"Authorization": ORS_API_KEY}
    body = {
        "coordinates": [
            [start[1], start[0]],   # OpenRouteService expects [lng, lat]
            [end[1], end[0]]
        ]
    }
    response = requests.post(url, json=body, headers=headers)
    response.raise_for_status()
    return response.json()

def print_route_info(name, data, api):
    if api == "geoapify":
        summary = data.get("features", [{}])[0].get("properties", {}).get("summary", {})
        print(f"{name} (Geoapify):")
        print(f"  Distance: {summary.get('distance', 'N/A')} meters")
        print(f"  Duration: {summary.get('duration', 'N/A')} seconds")
    elif api == "ors":
        summary = data.get("features", [{}])[0].get("properties", {}).get("summary", {})
        print(f"{name} (OpenRouteService):")
        print(f"  Distance: {summary.get('distance', 'N/A')} meters")
        print(f"  Duration: {summary.get('duration', 'N/A')} seconds")

if __name__ == "__main__":
    geoapify_result = get_geoapify_route(start, end)
    ors_result = get_ors_route(start, end)
    print_route_info("Brussels -> Namur", geoapify_result, "geoapify")
    print_route_info("Brussels -> Namur", ors_result, "ors")