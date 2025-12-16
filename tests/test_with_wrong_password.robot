*** Settings ***
Library    wifi_conn_lib.WifiLibrary

*** Variables ***
${ssid}    vvdn-testing-5g

*** Test Cases ***
Test With Wrong Password
    [Documentation]    Connecting to a SSID with wrong password and expecting connection to fail
    Scan For SSIDs
    Connect To Ssid    ${ssid}    invalidssid
    ${connected}=    Verify Connection    ${ssid}
    Should Not Be True    ${connected}
    ${ip}=    Get Curr Ip
    Should Be None    ${ip}