import requests
import json

def test_putbooking():
    auth_response = requests.post("https://restful-booker.herokuapp.com/auth",json={'username':'admin','password':'password123'})
    print(auth_response.json())
    token = auth_response.json()['token']
    response = requests.get("https://restful-booker.herokuapp.com/booking")

    # You can set the Accept header if you want JSON or XML (default is JSON)
    print(response.json())
    json_response = response.json()
    assert response.status_code == 200
    print(response.headers)
    assert response.headers['Content-Type'] == 'application/json; charset=utf-8'

    booking_id = 73
    url= f"https://restful-booker.herokuapp.com/booking/{booking_id}"
    headers = {
    "Accept": "application/json",
    "Content-Type": "application/json",
    "Cookie": f"token={token}"
    }
    data = {
    "firstname": "James",
    "lastname": "Brown",
    "totalprice": 111,
    "depositpaid": True,
    "bookingdates": {
    "checkin": "2018-01-01",
    "checkout": "2019-01-01"
    },
    "additionalneeds": "Breakfast"
    }
    update_booking = requests.put(url,json=data,headers=headers)
    # Step 5: Print the response
    print("Status code:", update_booking.status_code)
    try:
        print("Response JSON:", update_booking.json())
    except Exception:
        print("Response text:", update_booking.text)
test_putbooking()