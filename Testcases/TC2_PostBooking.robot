*** Settings ***
Library           RequestsLibrary
Library           Collections

*** Variables ***
${BASE_URL}       https://restful-booker.herokuapp.com
${BOOKING_URI}    /booking

*** Test Cases ***
Booking - Create And Validate Booking
    Create Session    mysession    ${BASE_URL}

    ${bookingdates}=    Create Dictionary    checkin=2018-01-01    checkout=2019-01-01
    ${body}=    Create Dictionary
    ...    firstname=Jim
    ...    lastname=Brown
    ...    totalprice=111
    ...    depositpaid=True
    ...    bookingdates=${bookingdates}

    ${headers}=    Create Dictionary    Content-Type=application/json

    ${response}=    Post Request    mysession    ${BOOKING_URI}    json=${body}    headers=${headers}

    Log To Console    Status Code: ${response.status_code}
    Log To Console    Response Body: ${response.content}
    Log To Console    Headers: ${response.headers}

    ${status_code}=    Convert To String    ${response.status_code}
    Should Be Equal    ${status_code}    200

    ${res_body}=    To JSON    ${response.content}
    Should Contain    ${res_body['booking']['firstname']}    Jim
