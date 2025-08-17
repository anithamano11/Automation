import requests
import json

# Correct endpoint for booking details

def test_booking():
    response = requests.get('https://restful-booker.herokuapp.com/booking/1')
    print(response.status_code)
    print(response.json())
    print(type(response.json()))
    json_response = response.json
    assert response.status_code == 200
    print(response.headers)
    response.headers['Content-Type']== 'application/json;charset=UTF-8'
test_booking()

#Retrieve the total amount


