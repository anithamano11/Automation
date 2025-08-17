

*** Settings ***
Library    RequestsLibrary




*** Variables ***
${base_url}    https://restful-booker.herokuapp.com


*** Test Cases ***
Booking - GetBookingIds
    create session    myssion    ${base_url}
    ${response}=    get request       myssion     /booking/
    Log To Console    ${response.status_code}
    Log To Console    ${response.content}
    Log To Console    ${response.headers}
    #Validations
    ${status_code}=  Convert To String      ${response.status_code}
    Should Be Equal    ${status_code}    200

    ${body}=    Convert To String    ${response.content}
    Should Contain    ${body}    bookingid

    ${ContentTypeValue}=    get from dictionary    ${response.headers}    Content-Type
    Should Be Equal    ${ContentTypeValue}    application/json