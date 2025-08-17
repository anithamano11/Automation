
import requests
import json

def test_get_request():

    response = requests.get("https://restful-booker.herokuapp.com/booking")

    # You can set the Accept header if you want JSON or XML (default is JSON)
    print(response.json())
    json_response = response.json()
    assert response.status_code == 200
    print(response.headers)
    assert response.headers['Content-Type'] == 'application/json; charset=utf-8'

    booking_id = 61 # Replace with any valid booking ID
    url = f"https://restful-booker.herokuapp.com/booking/{booking_id}"

    # You can set the Accept header if you want JSON or XML (default is JSON)
    headers = {
        "Accept": "application/json"
    }

    response = requests.get(url, headers=headers)
    print(response.json)
    print(response.text)         # Raw response as text
         # Parsed JSON (if response is JSON)
    print(type(response.text))   # Should be <class 'str'>
     # Should be <class 'dict'>
     #Reterive
test_get_request()