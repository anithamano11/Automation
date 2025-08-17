*** Settings ***
Library           RequestsLibrary
Library           Collections

*** Variables ***
${BASE_URL}       https://restful-booker.herokuapp.com
${BOOKING_ID}     1
${TOKEN}          abc123

*** Test Cases ***
Update Booking By ID
    Create Session    mysession    ${BASE_URL}

    ${bookingdates}=    Create Dictionary    checkin=2018-01-01    checkout=2019-01-01
    ${body}=    Create Dictionary
    ...    firstname=James
    ...    lastname=Brown
    ...    totalprice=111
    ...    depositpaid=True
    ...    bookingdates=${bookingdates}
    ...    additionalneeds=Breakfast

    ${headers}=    Create Dictionary
    ...    Content-Type=application/json
    ...    Accept=application/json
    ...    Cookie=token=${TOKEN}

    ${response}=    Put Request    mysession    /booking/${BOOKING_ID}    json=${body}    headers=${headers}

    Log To Console    Status Code: ${response.status_code}
    Log To Console    Response Body: ${response.content}

    Should Be Equal As Integers    ${response.status_code}    200
    ${res_json}=    To JSON    ${response.content}
    Should Be Equal    ${res_json['firstname']}    James
