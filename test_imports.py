print("Testing imports...")

try:
    from utils.web_server import WebServer
    print("WebServer OK")
except Exception as e:
    print(f"WebServer Error: {e}")

try:
    from behaviors.idle import idle_handler
    print("idle_handler OK")
except Exception as e:
    print(f"idle_handler Error: {e}")

try:
    from drivers.motor import DualMotor
    print("DualMotor OK")
except Exception as e:
    print(f"DualMotor Error: {e}")

print("All imports done.")
