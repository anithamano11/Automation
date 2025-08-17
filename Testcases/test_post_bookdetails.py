import requests
from test_payload import *
from Utilities.resources import *
import configparser
import os
from Utilities.Configurations import *

# 1. Create a booking (your code)
def test_post_booking():
    url = getConfig()['API']['endpoint']+ ApiResources.add_booking
    headers={"Content-Type": "application/json"}
    addbook_response = requests.post(url,allow_redirects=False,json=add_booking(),headers=headers,timeout=1)
    print(addbook_response.history)
    print(addbook_response)
    book_details = addbook_response.json()
    book_id = book_details['bookingid']
    print(f"Booking ID: {book_id}")



    # 2. Create an auth token (required for deletion)
    token_response = requests.post(
        "https://restful-booker.herokuapp.com/auth",
        json={"username": "admin", "password": "password123"}
    )
    token = token_response.json()['token']
    print(f"Token: {token}")

    # 3. Delete the booking (use DELETE, correct URL, and token)
    delete_response = requests.delete(
        f"https://restful-booker.herokuapp.com/booking/{book_id}",
        headers={
            "Accept": "application/json",
            "Cookie": f"token={token}"
        }
    )
    print(delete_response.text)

    # 4. Print status
    print(f"Delete status code: {delete_response.status_code}")
    if delete_response.status_code == 201:
        print("Booking deleted successfully!")
    else:
        print("Failed to delete booking.")

test_post_booking()
