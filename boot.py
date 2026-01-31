# 启动配置
import gc
from machine import Pin
import time

gc.collect()

# 紧急停止：上电立刻拉低所有电机引脚，防止乱转
# 左电机
Pin(2, Pin.OUT, value=0)
Pin(3, Pin.OUT, value=0)
# 右电机
Pin(4, Pin.OUT, value=0)
Pin(5, Pin.OUT, value=0)

print("Boot: Motors stopped.")
