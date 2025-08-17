
book_details = {
    "firstname": "Sally",
    "lastname": "Brown",
    "totalprice": 111,
    "depositpaid": True,
    "bookingdates": {
        "checkin": "2013-02-23",
        "checkout": "2014-10-23"
    },
    "additionalneeds": "Breakfast"
}
print(type(book_details))
print(book_details['firstname'])

book_id = [
  {
    "bookingid": 3
  },
  {
    "bookingid": 2
  },
  {
    "bookingid": 3
  },
  {
    "bookingid": 4
  }
]
for id in book_id :
    print(id)
    if id['bookingid'] == 3 :
        print("success")
        assert id['bookingid'] == 3



