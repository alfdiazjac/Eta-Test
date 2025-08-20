from geoapify import get_geoapify_route
from openrouteservice import get_ors_route

# Example coordinates (longitude, latitude)
start = (-0.1276, 51.5074)  # London
end = (2.3522, 48.8566)     # Paris

# Geoapify
geoapify_result = get_geoapify_route(start, end)
print("Geoapify Route:", geoapify_result)

# OpenRouteService
ors_result = get_ors_route(start, end)
print("OpenRouteService Route:", ors_result)