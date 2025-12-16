*** Settings ***
Library    DebugLibrary
Library    src.wifi_conn_lib.WifiLibrary
Library    Collections


*** Variables ***
${ssid}    vvdn-testing-5g
${password}    123456789
${host_to_ping}    192.168.10.2

*** Test Cases ***
Disconnect Test
    [Documentation]    Disconnect from any connected SSID before starting tests
    Disconnect From Ssid
    Sleep    2s
Scan For SSIDs
    [Documentation]    Scans for SSIDs and logs to console
    # Debug
    ${ssids}=    Scan For Ssid
    # Debug
    Log    ${ssids}
    List Should Contain Value    ${ssids}    ${ssid}

Connect To WiFi
    [Documentation]    Connect to WiFi using SSID and password
    ${connection_status}=    Connect To Ssid    ${ssid}    ${password}
    Log    connection status: ${connection_status}
    Should Contain    ${connection_status}    Connection request was completed successfully
    ${status}=    Verify Connection    ${ssid}
    Should Be True    ${status}

Get IP Address
    [Documentation]    Ensure client receives a valid IPv4 address
    ${ip}=    Get Curr Ip
    Log    Assigned IP: ${ip}
    Should Match Regexp    ${ip}    \\d+\.\\d+\.\\d+\.\\d+

Ping Host
    [Documentation]    Verify connectivity by pinging to accesspoint
    ${ping}=    Ping A Host    8.8.8.8
    Log    Ping Output: ${ping}
    Should Be True    ${ping}










