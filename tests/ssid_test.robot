*** Settings ***
Library    C:/Users/attuluri.koushik_vvd/Documents/mytask/APClientTests/src/wifi_conn_lib.py:WindowsClientConfig

*** Variables ***
@{ssids}    home    office    meetingroom    kitchen    balcony

*** Test Cases ***
Test SSID Connections
    [Documentation]    Connect to each SSID, verify 5GHz band, valid IP, then disconnect.
    FOR    ${ssid}    IN    @{ssids}
        Connect To Ssid    ${ssid}    ${ssid}
        ${band}=    Get Connected Band
        Should Be Equal    ${band}    5 GHz
        ${ip}=    Get Curr Ip
        Should Match Regexp    ${ip}    \\d+\.\\d+\.\\d+\.\\d+
        Disconnect From Ssid
    END