from utils.web_server import WebServer

class FakeRobot:
    class FakeMotors:
        def forward(self): print("forward")
        def backward(self): print("backward")
        def turn_left(self): print("left")
        def turn_right(self): print("right")
        def stop(self): print("stop")
    class FakeAnimator:
        def show_face(self, f): print(f"face: {f}")
    motors = FakeMotors()
    animator = FakeAnimator()

print("Starting test server...")
ws = WebServer()
ws.start()

robot = FakeRobot()

print("Server ready. Waiting for requests (30s)...")
import time
for i in range(60):
    ws.handle_request(robot)
    time.sleep(0.5)
print("Test done.")
