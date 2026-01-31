import network
import time

def tough_scan():
    print("Initializing WLAN...")
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.disconnect()
    
    print("Waiting 2s for WiFi radio to stabilize...")
    time.sleep(2)
    
    print("Scanning...")
    try:
        nets = wlan.scan()
        if not nets:
            print("Scan returned empty list. Retrying in 1s...")
            time.sleep(1)
            nets = wlan.scan()
            
        print(f"Networks found: {len(nets)}")
        for n in nets:
            try:
                ssid = n[0].decode('utf-8')
            except:
                ssid = str(n[0])
            print(f"SSID: {ssid} | Signal: {n[3]}")
            
    except Exception as e:
        print(f"Scan error: {e}")

if __name__ == "__main__":
    tough_scan()
