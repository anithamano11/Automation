def add_booking():
    body ={
        "firstname": "Jimm",
        "lastname": "Brownm",
        "totalprice": 1110,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2018-01-01",
            "checkout": "2019-01-01"
        },
        "additionalneeds": "Breakfast"
    }
    return body