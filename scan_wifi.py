import network
import time

def scan_wifi():
    print("=== WiFi Scan Start ===")
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    
    # scan() returns a list of tuples with:
    # (ssid, bssid, channel, RSSI, authmode, hidden)
    try:
        networks = wlan.scan()
        print(f"Found {len(networks)} networks:")
        print("-" * 40)
        print(f"{'SSID':<30} | {'RSSI':<5}")
        print("-" * 40)
        
        found_target = False
        target_guess = "ChinaNet"
        
        for nets in networks:
            ssid = nets[0].decode('utf-8')
            rssi = nets[3]
            print(f"{ssid:<30} | {rssi:<5}")
            
            if target_guess in ssid:
                found_target = True
                
        print("-" * 40)
        
    except Exception as e:
        print(f"Scan failed: {e}")

    print("=== WiFi Scan End ===")

if __name__ == "__main__":
    scan_wifi()
