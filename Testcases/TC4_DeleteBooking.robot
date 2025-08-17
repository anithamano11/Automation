*** Settings ***
Library           RequestsLibrary
Library           Collections

*** Variables ***
${BASE_URL}       https://restful-booker.herokuapp.com
${BOOKING_ID}     1
${TOKEN}          abc123

*** Test Cases ***
    Create Session    mysession    ${BASE_URL}

    ${response}=    Delete Request        mysession    /booking/${BOOKING_ID}    json=${body}    headers=${headers}

    Log To Console    Status Code: ${response.status_code}
    Log To Console    Response Body: ${response.content}

    Should Be Equal As Integers    ${response.status_code}    200
    ${res_json}=    To JSON    ${response.content}
    Should Be Equal    ${res_json['firstname']}    James

