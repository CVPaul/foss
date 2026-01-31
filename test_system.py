print("Full system test...")
import time

try:
    from machine import Pin, I2C
    import config
    from drivers.ssd1306 import SSD1306
    from drivers.motor import DualMotor
    from display.animator import Animator
    from display.faces import NORMAL, HAPPY
    from utils.web_server import WebServer
    from utils.wifi import connect
    
    print("1. All imports OK")
    
    # Init display
    i2c = I2C(0, sda=Pin(config.PIN_SDA), scl=Pin(config.PIN_SCL), freq=config.I2C_FREQ)
    display = SSD1306(config.OLED_WIDTH, config.OLED_HEIGHT, i2c, addr=config.OLED_ADDR)
    print("2. Display OK")
    
    # Init motors
    motors = DualMotor(
        config.PIN_MOTOR_LEFT_IN1,
        config.PIN_MOTOR_LEFT_IN2,
        config.PIN_MOTOR_RIGHT_IN1,
        config.PIN_MOTOR_RIGHT_IN2
    )
    motors.stop()
    print("3. Motors OK")
    
    # Init animator
    animator = Animator(display)
    animator.show_face(NORMAL)
    print("4. Animator OK")
    
    # Test web server
    ws = WebServer()
    started = ws.start()
    print(f"5. WebServer started: {started}")
    
    # Show test screen
    display.fill(0)
    display.text("TEST OK", 30, 28)
    display.show()
    
    print("System test complete!")
    
except Exception as e:
    import sys
    print(f"ERROR: {e}")
    sys.print_exception(e)
