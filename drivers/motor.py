# L298N 电机驱动模块

from machine import Pin


class Motor:
    """单电机控制类"""
    
    def __init__(self, pin_in1, pin_in2):
        """
        初始化电机
        
        Args:
            pin_in1: IN1引脚号 (正转)
            pin_in2: IN2引脚号 (反转)
        """
        # 交换引脚以修正方向
        self.in1 = Pin(pin_in2, Pin.OUT)
        self.in2 = Pin(pin_in1, Pin.OUT)
        self.stop()
    
    def forward(self):
        """正转"""
        self.in1.value(1)
        self.in2.value(0)
    
    def backward(self):
        """反转"""
        self.in1.value(0)
        self.in2.value(1)
    
    def stop(self):
        """停止(滑行)"""
        self.in1.value(0)
        self.in2.value(0)
    
    def brake(self):
        """制动"""
        self.in1.value(1)
        self.in2.value(1)


class DualMotor:
    """双电机控制类 (左右电机)"""
    
    def __init__(self, left_in1, left_in2, right_in1, right_in2):
        """
        初始化双电机
        
        Args:
            left_in1, left_in2: 左电机引脚
            right_in1, right_in2: 右电机引脚
        """
        self.left = Motor(left_in1, left_in2)
        self.right = Motor(right_in1, right_in2)
    
    def forward(self):
        """双电机正转"""
        self.left.forward()
        self.right.forward()
    
    def backward(self):
        """双电机反转"""
        self.left.backward()
        self.right.backward()
    
    def turn_left(self):
        """左转 (右电机正转，左电机反转)"""
        self.left.backward()
        self.right.forward()
    
    def turn_right(self):
        """右转 (左电机正转，右电机反转)"""
        self.left.forward()
        self.right.backward()
    
    def stop(self):
        """停止"""
        self.left.stop()
        self.right.stop()
    
    def brake(self):
        """制动"""
        self.left.brake()
        self.right.brake()
    
    def nod_yes(self, duration_ms=200):
        """点头动作 (两个电机同向运动)"""
        import time
        self.forward()
        time.sleep_ms(duration_ms)
        self.backward()
        time.sleep_ms(duration_ms)
        self.stop()
    
    def shake_no(self, duration_ms=200):
        """摇头动作 (两个电机反向运动)"""
        import time
        self.turn_left()
        time.sleep_ms(duration_ms)
        self.turn_right()
        time.sleep_ms(duration_ms)
        self.stop()
