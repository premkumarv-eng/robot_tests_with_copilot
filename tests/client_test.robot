*** Settings ***
Library    DebugLibrary
# Library    ../src/wifi_conn_lib.py:WindowsClientConfig
# Library    ../src/wifi_conn_lib.py:WindowsClientConfig
# Library    C:/Users/attuluri.koushik_vvd/Documents/mytask/APClientTests/src/wifi_conn_lib.py:WindowsClientConfig
# Library    src.wifi_conn_lib    WindowsClientConfig
Library    wifi_conn_lib.WifiLibrary
Library    Collections


*** Variables ***
${ssid}    vvdn-testing-5g
${password}    9100158188
${host_to_ping}    8.8.8.8

*** Test Cases ***
Scan For SSIDs
    [Documentation]    Scans for SSIDs and logs to console
    # Debug
    ${ssids}=    Scan For Ssid
    # Debug
    Log    ${ssids}
    List Should Contain Value    ${ssids}    ${ssid}

Connect To WiFi
    [Documentation]    Connect to WiFi using SSID and password
    Connect To Wifi    ${SSID}    ${PASSWORD}
    ${status}=    Verify Connection    ${ssid}
    Should Be True    ${status}

Get IP Address
    [Documentation]    Ensure client receives a valid IPv4 address
    ${ip}=    Get Curr Ip
    Log    Assigned IP: ${ip}
    Should Match Regexp    ${ip}    \d+\.\d+\.\d+\.\d+

Ping Host
    [Documentation]    Verify connectivity by pinging a known host
    ${ping}=    Ping A Host    8.8.8.8
    Log    Ping Output: ${ping[1]}
    Should Be True    ${ping[0]}










