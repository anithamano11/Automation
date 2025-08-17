*** Settings ***

Documentation    To Validate the Login form
Library           SeleniumLibrary


*** Test Cases ***
Validate UnSuccessful login
    open the browser with the Mortgage Payment url
    Fill the login form
    # wait until it checks and display the error message
    #verify error message is incorrect

*** Keywords ***
open the browser with the Mortgage Payment url
    Create Webdriver    Chrome
    Go To               https://rahulshettyacademy.com/loginpagePractise/

Fill the login form
    Input Text        id:username    rahulshettyacademy
    Input Password    id:password    anitha
    Click Button      signInBtn