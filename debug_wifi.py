import network
import time
import config

def debug_connection():
    print("=== WiFi Connection Debug ===")
    print(f"Target SSID: '{config.WIFI_SSID}'")
    print(f"Password: '{config.WIFI_PASSWORD}'")
    
    station = network.WLAN(network.STA_IF)
    station.active(True)
    
    print("Disconnecting current status...")
    station.disconnect()
    time.sleep(1)
    
    print("Connecting...")
    station.connect(config.WIFI_SSID, config.WIFI_PASSWORD)
    
    # Poll status
    for i in range(15):
        stat = station.status()
        connected = station.isconnected()
        print(f"Sec {i+1}: Status={stat}, Connected={connected}")
        
        if connected:
            print("\nSUCCESS! IP Address:")
            print(station.ifconfig())
            return
            
        # Check for specific failure codes (Common ESP32 codes)
        if stat == network.STAT_WRONG_PASSWORD:
            print("FAILURE: Wrong Password!")
            return
        elif stat == network.STAT_NO_AP_FOUND:
            print("FAILURE: AP Not Found!")
            return
        elif stat == network.STAT_CONNECT_FAIL:
            print("FAILURE: Connection Failed (Generic)!")
            return
            
        time.sleep(1)
        
    print("\nTIMEOUT: Could not connect within 15 seconds.")
    print("Tips: Check password carefully. Check if MAC address filtering is on router.")

if __name__ == "__main__":
    debug_connection()
