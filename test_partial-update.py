import requests

def test_partial_update():
    # 1. Authenticate
    auth_response = requests.post(
        "https://restful-booker.herokuapp.com/auth",
        json={'username': 'admin', 'password': 'password123'}
    )
    print("Auth Response:", auth_response.json())
    token = auth_response.json().get('token')

    # 2. Get a booking (for example, get booking ID 608)
    booking_id = 608
    get_response = requests.get(f"https://restful-booker.herokuapp.com/booking/{booking_id}")
    print(f"Booking {booking_id} details:", get_response.json())
    assert get_response.status_code == 200

    # 3. Update booking (full update, since only PUT is supported)
    url = f"https://restful-booker.herokuapp.com/booking/{booking_id}"
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Cookie": f"token={token}"
    }
    # Note: PUT requires the full booking data, not just firstname/lastname.
    # To update only some fields, you must provide the rest from the original booking.
    # For demo, we'll just use firstname/lastname and mock the rest (not recommended for real use).
    # In real code, you would fetch the booking, update only the fields you want, then PUT the whole object.
    data = {
        "firstname": "Anitha",
        "lastname": "Basker",
        # The following are required for PUT, but normally you would get them from the booking
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2018-01-01",
            "checkout": "2019-01-01"
        },
        "additionalneeds": "Breakfast"
    }
    update_response = requests.put(url, json=data, headers=headers)
    print("Update Status code:", update_response.status_code)
    try:
        print("Update Response JSON:", update_response.json())
    except Exception:
        print("Update Response text:", update_response.text)

test_partial_update()
