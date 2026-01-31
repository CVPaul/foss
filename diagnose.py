import machine
import time
from machine import Pin, I2C

print("\n=== DIAGNOSTIC START ===")

# 1. 再次确认电机停止
p2 = Pin(2, Pin.OUT, value=0)
p3 = Pin(3, Pin.OUT, value=0)
p4 = Pin(4, Pin.OUT, value=0)
p5 = Pin(5, Pin.OUT, value=0)
print("1. Motors stopped.")

# 2. 扫描 I2C
print("2. Scanning I2C...")
try:
    i2c = I2C(0, sda=Pin(8), scl=Pin(9), freq=400000)
    devices = i2c.scan()
    if not devices:
        print("   ERROR: No I2C devices found! Check wiring.")
    else:
        print(f"   Success: Found {len(devices)} devices: {[hex(d) for d in devices]}")
        if 0x3C in devices:
            print("   OLED (0x3C) found.")
            
            # 3. 尝试驱动显示屏
            print("3. Testing OLED display...")
            from drivers.ssd1306 import SSD1306
            display = SSD1306(128, 64, i2c, addr=0x3C)
            display.fill(0)
            display.text("TEST OK", 10, 10)
            display.show()
            print("   Display updated. You should see 'TEST OK'.")
        else:
            print("   WARNING: OLED (0x3C) NOT found.")
except Exception as e:
    print(f"   I2C Error: {e}")

# 4. 测试 WiFi 连接
print("4. Testing WiFi...")
import network
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
if wlan.isconnected():
    print(f"   Already connected: {wlan.ifconfig()[0]}")
else:
    print("   Not connected yet.")

print("=== DIAGNOSTIC END ===\n")
