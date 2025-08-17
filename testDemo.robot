*** Settings ***
Library    Collections
Library    Requests

*** Variables ***
${base_url}    http://216.10.245.166

*** Test Cases ***
Play around with dictionary
    ${data}=    Create Dictionary    name=rahulshetty    course=robot    website=rahulshettyacademy.com
    Log    ${data}
    Dictionary Should Contain Key    ${data}    name
    ${url}=    Get From Dictionary    ${data}    website
    Log    ${url}

Add Book into Library Databases
    ${req_body}=    Create Dictionary    name=The king of life    isbn=12345    aisle=56678    author=rahulshetty
    ${response}=    POST    library   ${base_url} /Library/Addbook.php    json=${req_body}    expected_status=200
    Log    ${response.json()}
    Dictionary Should Contain Key    ${response.json()}    ID
    log ${book_id}
    Should Be Equal As Strings    successfully added    ${respomse.json()}[Msg]
    status should be     200    ${response}