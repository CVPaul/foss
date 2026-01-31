import network
import time
import config

def connect():
    """连接WiFi，失败则开启热点"""
    # ============ 1. 尝试连接路由器 (STA) ============
    print("Init STA mode...")
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.disconnect()
    time.sleep_ms(200)
    
    print(f"Connecting to {config.WIFI_SSID}...")
    try:
        wlan.connect(config.WIFI_SSID, config.WIFI_PASSWORD)
    except Exception as e:
        print(f"Connect error: {e}")
        
    # 等待连接 (15秒超时)
    max_wait = 15
    while max_wait > 0:
        if wlan.isconnected():
            ip = wlan.ifconfig()[0]
            print(f"STA Connected! IP: {ip}")
            return ip, False # False means NOT AP mode
        
        status = wlan.status()
        # print(f"Status: {status}")
        max_wait -= 1
        time.sleep(1)
        
    print("STA connection failed. Switching to AP mode...")
    
    # ============ 2. 失败开启热点 (AP) ============
    wlan.active(False) 
    
    ap = network.WLAN(network.AP_IF)
    ap.active(True)
    
    # 配置 AP
    ap_ssid = "Robot-Core"
    try:
        # 尝试设置开放热点
        ap.config(ssid=ap_ssid, security=0)
    except:
        # 兼容写法
        ap.config(essid=ap_ssid, authmode=0)
        
    # 等待 AP 启动
    for _ in range(5):
        if ap.active(): 
            break
        time.sleep(0.5)
        
    ip = ap.ifconfig()[0]
    print(f"AP Mode Started. Connect to '{ap_ssid}'")
    print(f"IP: {ip}")
    return ip, True # True means IS AP mode
