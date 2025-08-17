import requests
import pytest

API_KEY = "https://i.clarity.ms/collec"
BASE_URL_GEOCODE = "https://api.openweathermap.org/geo/1.0/direct"
BASE_URL_WEATHER = "https://api.openweathermap.org/data/2.5/weather"

@pytest.mark.parametrize("city,expected_status,expected_in_response", [
    ("paris", 200, "Paris"),
    ("paris,CA", 200, "Canada"),
    ("xyznonexistentcity", 200, None),  # Should return empty list
    ("", 200, None),                    # Should return empty list or error
])
def test_city_search(city, expected_status, expected_in_response):
    params = {"q": city, "limit": 5, "appid": API_KEY}
    response = requests.get(BASE_URL_GEOCODE, params=params)
    print(f"City Search API: {response.url}")
    print(f"Status Code: {response.status_code}")
    print(f"Response Time: {response.elapsed.total_seconds() * 1000:.2f} ms")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == expected_status
    assert response.elapsed.total_seconds() * 1000 < 1000  # Response time < 1000 ms

    if expected_in_response:
        # For positive cases, check if expected city/country is in response
        found = any(expected_in_response.lower() in (item.get("country", "") + item.get("name", "")).lower() for item in response.json())
        assert found
    else:
        # For negative cases, response should be empty list
        assert response.json() == []

def get_paris_canada_lat_lon():
    # Helper to get Paris, Canada lat/lon
    params = {"q": "paris,CA", "limit": 1, "appid": API_KEY}
    response = requests.get(BASE_URL_GEOCODE, params=params)
    data = response.json()
    if data:
        return data[0]['lat'], data[0]['lon']
    return None, None

@pytest.mark.parametrize("lat,lon,expected_status,expected_city,expected_country", [
    (*get_paris_canada_lat_lon(), 200, "Paris", "CA"),
    (999, 999, 400, None, None),  # Invalid lat/lon
])
def test_city_weather(lat, lon, expected_status, expected_city, expected_country):
    params = {"lat": lat, "lon": lon, "appid": API_KEY}
    response = requests.get(BASE_URL_WEATHER, params=params)
    print(f"Weather API: {response.url}")
    print(f"Status Code: {response.status_code}")
    print(f"Response Time: {response.elapsed.total_seconds() * 1000:.2f} ms")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == expected_status
    assert response.elapsed.total_seconds() * 1000 < 1000  # Response time < 1000 ms

    if expected_city and expected_country:
        data = response.json()
        assert data["name"].lower() == expected_city.lower()
        assert data["sys"]["country"].lower() == expected_country.lower()

def test_city_search_invalid_key():
    params = {"q": "paris", "limit": 5, "appid": "INVALID_KEY"}
    response = requests.get(BASE_URL_GEOCODE, params=params)
    print(f"Invalid Key Search API: {response.url}")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 401

def test_city_weather_invalid_key():
    lat, lon = get_paris_canada_lat_lon()
    params = {"lat": lat, "lon": lon, "appid": "INVALID_KEY"}
    response = requests.get(BASE_URL_WEATHER, params=params)
    print(f"Invalid Key Weather API: {response.url}")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 401
