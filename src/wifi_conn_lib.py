import subprocess
import re
from abc import ABC, abstractmethod

class ClientConfig(ABC):
    def __init__(self):
        pass
    
    @abstractmethod
    def scan_for_ssid(self):
        pass

    @abstractmethod
    def connect_to_ssid(self, ssid, password):
        pass
    
    @abstractmethod
    def verify_connection(self):
        pass
    
    @abstractmethod
    def get_curr_ip(self):
        pass
    
    @abstractmethod
    def ping_a_host():
        pass

class WindowsClientConfig(ClientConfig):
    def __init__(self):
        self.available_networks = {}
        self.ip_addr = None

    def scan_for_ssid(self):
        cmd = "netsh wlan show networks mode=bssid"
        p_output = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        networks_cmd_output = p_output.stdout
        print(networks_cmd_output)
        # ssids = re.findall(r'SSID \d+ : (.*)', networks_cmd_output)
        # bssids = re.findall(r'(BSSID \d)', networks_cmd_output)
        # bands = re.findall(r'/Band\s+:\s(2.4 GHz|5 GHz)/gm', networks_cmd_output)
        networks = re.split(r'SSID \d+ :', networks_cmd_output)
        ssids = {}
        for network in networks[1:]:
            bssid_networks = re.split(r'BSSID', network)
            bssids = []
            
            for bssid_network in bssid_networks[1:]:
                bssid={}
                for line in bssid_network.split('\n'):
                    if not line.strip():
                        continue
                    key, value = line.split(':', maxsplit=1)
                    bssid[key.strip()] = value.strip()
                bssids.append(bssid)
            ssid = network.split('\n')[0].strip()
            self.available_networks[ssid] = bssids
        return self.available_networks  

    def generate_xml(self, ssid, password):
        xml_template = f'''<?xml version="1.0"?>
            <WLANProfile xmlns="http://www.microsoft.com/networking/WLAN/profile/v1">
                <name>{ssid}</name>
                <SSIDConfig>
                    <SSID>
                        <name>{ssid}</name>
                    </SSID>
                </SSIDConfig>
                <connectionType>ESS</connectionType>
                <connectionMode>auto</connectionMode>
                <MSM>
                    <security>
                        <authEncryption>
                            <authentication>WPA2PSK</authentication>
                            <encryption>AES</encryption>
                            <useOneX>false</useOneX>
                        </authEncryption>
                        <sharedKey>
                            <keyType>passPhrase</keyType>
                            <protected>false</protected>
                            <keyMaterial>{password}</keyMaterial>
                        </sharedKey>
                    </security>
                </MSM>
            </WLANProfile>
            '''     
        # save this xml as   ssidname.xml
        profile_name = f"{ssid}_profile.xml"
        with open(profile_name, "w") as f:
            f.write(xml_template)
        return profile_name

    def connect_to_ssid(self, ssid, password):
        xml_profile_name = self.generate_xml(ssid, password)
        subprocess.run(f'netsh wlan add profile filename="{xml_profile_name}"', capture_output=True, 
                       text=True, shell=True)
        p_output = subprocess.run(f'netsh wlan connect name="{ssid}"', capture_output=True, 
                       text=True, shell=True)
        return p_output.stdout
    
    def verify_connection(self, ssid):
        p_output = subprocess.run('netsh wlan show interfaces', capture_output=True, 
                       text=True, shell=True)
        conn_output = p_output.stdout
        return ssid in conn_output

    def get_curr_ip(self):
        adapter_name = 'Wi-Fi'
        cmd = f'netsh interface ipv4 show addresses name="{adapter_name}"'
        p_output = subprocess.run(cmd, capture_output=True, text=True, shell=True)


        ip_address = re.findall(r'IP Address:\s+(\d+.\d+.\d+.\d+)', p_output.stdout)
        if ip_address:
            self.ip_addr = ip_address[0]
            return ip_address[0]
        return None
    
    def ping_a_host(self, host='8.8.8.8'):
        result = subprocess.run(["ping", "-n", "2", host], capture_output=True, text=True)
        success = "(0% loss)" in result.stdout
        return success

    def disconnect_from_ssid(self):
        subprocess.run('netsh wlan disconnect', capture_output=True, text=True, shell=True)

    def get_connected_band(self):
        # Get current connected SSID
        p_output = subprocess.run('netsh wlan show interfaces', capture_output=True, text=True, shell=True)
        ssid_match = re.search(r'SSID\s+:\s+(\w+)', p_output.stdout)
        if not ssid_match:
            return None
        ssid = ssid_match.group(1)
        # Rescan if needed
        if ssid not in self.available_networks:
            self.scan_for_ssid()
        if ssid in self.available_networks:
            for bssid in self.available_networks[ssid]:
                if 'Band' in bssid:
                    return bssid['Band']
        return None


class APConfig:
    def __init__(self):
        pass

# Robot wrapper class
class WifiLibrary:
    def __init__(self):
        self.client = WindowsClientConfig()

    def scan_for_ssid(self):
        return self.client.scan_for_ssid()
    
    def connect_to_ssid(self, ssid, password):
        return self.client.connect_to_ssid(ssid, password)
    
    def verify_connection(self, ssid):
        return self.client.verify_connection(ssid)

    def get_curr_ip(self):
        return self.client.get_curr_ip()
    
    def ping_a_host(self, host='8.8.8.8'):
        return self.client.ping_a_host(host)
    
    def disconnect_from_ssid(self):
        self.client.disconnect_from_ssid()
    
    def connected_band(self):
        return self.client.get_connected_band()