*** Settings ***
Library    RequestsLibrary
Library    Collections
Suite Setup    Create Session    booking    https://restful-booker.herokuapp.com    verify=False

*** Variables ***
${AUTH_URL}           /auth
${BOOKING_URL}        booking?firstname=sally&lastname=brown
${USERNAME}           admin
${PASSWORD}           password123
${CONTENT_TYPE}       application/json
${ACCEPT}             application/json
${TOKEN}              None
${BOOKING_ID}         None
${BASE_URL}           https://restful-booker.herokuapp.com

*** Test Cases ***
Authenticate and Get Token
    ${auth_body}=    Create Dictionary    username=${USERNAME}    password=${PASSWORD}
    ${headers}=      Create Dictionary    Content-Type=${CONTENT_TYPE}
    ${resp}=         Post On Session    booking    ${AUTH_URL}    json=${auth_body}    headers=${headers}
    Should Be Equal As Integers    ${resp.status_code}    200
    ${resp_json}=    Set Variable    ${resp.json()}
    Set Suite Variable    ${TOKEN}    ${resp_json['token']}
    Log    Auth Token: ${TOKEN}

Create Booking
    Create Session    booking    ${BASE_URL}

    ${bookingdates}=    Create Dictionary    checkin=2018-01-01    checkout=2019-01-01
    ${body}=    Create Dictionary
    ...    firstname=Jim
    ...    lastname=Brown
    ...    totalprice=111
    ...    depositpaid=True
    ...    bookingdates=${bookingdates}
    ...    additionalneeds=Breakfast

    ${headers}=    Create Dictionary
    ...    Content-Type=${CONTENT_TYPE}
    ...    Accept=${ACCEPT}

    ${response}=    POST On Session    booking    ${BOOKING_PATH}    json=${body}    headers=${headers}
    Should Be Equal As Integers    ${response.status_code}    200

    ${resp_json}=    Set Variable    ${response.json()}
    Log    Created Booking ID: ${resp_json['bookingid']}
Get Booking By ID

    Create And Get Booking By ID
    Create Session    booking    ${BASE_URL}

    ${booking_body}=    Create Dictionary
    ...    firstname=John
    ...    lastname=Doe
    ...    totalprice=123
    ...    depositpaid=True
    ...    bookingdates={"checkin": "2023-01-01", "checkout": "2023-01-02"}
    ...    additionalneeds=Breakfast

    ${headers}=    Create Dictionary    Content-Type=${CONTENT_TYPE}    Accept=${CONTENT_TYPE}

    ${resp}=    POST On Session    booking    ${BOOKING_URL}    json=${booking_body}    headers=${headers}
    Should Be Equal As Integers    ${resp.status_code}    200

    ${resp_json}=    Set Variable    ${resp.json()}
    ${bookingid}=    Set Variable    ${resp_json['bookingid']}
    Log    Created booking ID: ${bookingid}

    ${get_resp}=    GET On Session    booking    ${BOOKING_URL}/${bookingid}    headers=${headers}
    Should Be Equal As Integers    ${get_resp.status_code}    200

    ${booking}=    Set Variable    ${get_resp.json()}
    Log    ${booking}
    Should Be Equal    ${booking['firstname']}    John
    Should Be Equal    ${booking['lastname']}     Doe



Update Booking
    ${updated_data}=    Create Dictionary
    ...    firstname=James
    ...    lastname=Brown
    ...    totalprice=222
    ...    depositpaid=${True}
    ...    bookingdates=${{'checkin': '2020-01-01', 'checkout': '2021-01-01'}}
    ...    additionalneeds=Lunch
    ${headers}=    Create Dictionary
    ...    Content-Type=${CONTENT_TYPE}
    ...    Accept=${ACCEPT}
    ...    Cookie=token=${TOKEN}
    ${resp}=    PUT On Session    booking    ${BOOKING_URL}/${BOOKING_ID}    json=${updated_data}    headers=${headers}
    Should Be Equal As Integers    ${resp.status_code}    200
    Log    ${resp.text}

Partial Update Booking
    ${patch_data}=    Create Dictionary    firstname=Jamie    lastname=Brownie
    ${headers}=    Create Dictionary
    ...    Content-Type=${CONTENT_TYPE}
    ...    Accept=${ACCEPT}
    ...    Cookie=token=${TOKEN}
    ${resp}=    PATCH On Session    booking    ${BOOKING_URL}/${BOOKING_ID}    json=${patch_data}    headers=${headers}
    Should Be Equal As Integers    ${resp.status_code}    200
    Log    ${resp.text}

Delete Booking
    ${booking_data}=    Create Dictionary
    ${headers}=    Create Dictionary    Cookie=token=${TOKEN}
    ${resp}=    DELETE On Session    booking    ${BOOKING_URL}/${BOOKING_ID}    headers=${headers}
    Should Be Equal As Integers    ${resp.status_code}    201
    Log    Deleted booking ID: ${BOOKING_ID}

Ping Server
    ${resp}=    GET On Session    booking    /ping
    Should Be Equal As Integers    ${resp.status_code}    201
