import network
import time
import config

def diagnose():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.disconnect()
    time.sleep(1)
    
    print(f"Connecting to {config.WIFI_SSID}...")
    wlan.connect(config.WIFI_SSID, config.WIFI_PASSWORD)
    
    for i in range(15):
        status = wlan.status()
        is_connected = wlan.isconnected()
        print(f"Time {i}s | Status: {status} | Connected: {is_connected}")
        
        if is_connected:
            print(f"Success! IP: {wlan.ifconfig()}")
            return
            
        time.sleep(1)
    
    print("Failed to connect.")

if __name__ == "__main__":
    diagnose()
