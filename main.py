# 桌面情感陪伴机器人 - 主程序
# ESP32-C3 + MicroPython

import time
from machine import Pin, I2C

# 导入配置
import config

# 导入驱动
from drivers.ssd1306 import SSD1306
from drivers.motor import DualMotor

# 导入显示
from display.animator import Animator
from display.faces import NORMAL, HAPPY

# 导入行为
from behaviors.idle import idle_handler, on_enter_idle
from behaviors.explore import explore_handler, on_enter_explore
from behaviors.sleep import sleep_handler, on_enter_sleep, on_exit_sleep

# 导入工具
from utils.state_machine import StateMachine
from utils.wifi import connect
from utils.web_server import WebServer

class Robot:
    """桌面机器人主类"""
    
    def __init__(self):
        """初始化机器人"""
        print("初始化桌面机器人...")
        
        # 初始化I2C和显示屏
        self.i2c = I2C(0, 
                       sda=Pin(config.PIN_SDA), 
                       scl=Pin(config.PIN_SCL),
                       freq=config.I2C_FREQ)
        self.display = SSD1306(config.OLED_WIDTH, 
                               config.OLED_HEIGHT, 
                               self.i2c,
                               addr=config.OLED_ADDR)
        print("  OLED显示屏初始化完成")
        
        # 初始化动画器
        self.animator = Animator(self.display)
        
        # 初始化电机
        self.motors = DualMotor(
            config.PIN_MOTOR_LEFT_IN1,
            config.PIN_MOTOR_LEFT_IN2,
            config.PIN_MOTOR_RIGHT_IN1,
            config.PIN_MOTOR_RIGHT_IN2
        )
        print("  电机驱动初始化完成")
        
        # 初始化开关
        self.switch = Pin(config.PIN_SWITCH, Pin.IN, Pin.PULL_UP)
        self.switch_pressed = False
        self.last_switch_state = 1  # 上拉，默认高电平
        print("  开关初始化完成")
        
        # 初始化状态机
        self._setup_state_machine()
        print("  状态机初始化完成")
        
        print("机器人初始化完成！")
    
    def _setup_state_machine(self):
        """配置状态机"""
        self.sm = StateMachine(config.STATE_IDLE)
        
        # 注册状态处理器
        self.sm.register_state(config.STATE_IDLE, 
                               lambda sm, elapsed: idle_handler(self, elapsed))
        self.sm.register_state(config.STATE_EXPLORE, 
                               lambda sm, elapsed: explore_handler(self, elapsed))
        self.sm.register_state(config.STATE_SLEEP, 
                               lambda sm, elapsed: sleep_handler(self, elapsed))
        
        # 注册状态转换处理器
        self.sm.register_transition(config.STATE_SLEEP, config.STATE_IDLE,
                                    lambda sm: on_exit_sleep(self))
        self.sm.register_transition(config.STATE_SLEEP, config.STATE_EXPLORE,
                                    lambda sm: on_exit_sleep(self))
    
    def check_switch(self):
        """
        检查开关状态
        
        Returns:
            True 如果检测到按下事件
        """
        current_state = self.switch.value()
        
        # 检测下降沿（按下）
        if self.last_switch_state == 1 and current_state == 0:
            self.last_switch_state = current_state
            time.sleep_ms(50)  # 消抖
            return True
        
        self.last_switch_state = current_state
        return False
    
    def handle_switch_event(self):
        """处理开关按下事件"""
        current_state = self.sm.current_state
        
        if current_state == config.STATE_SLEEP:
            # 唤醒 -> 探索
            self.sm.change_state(config.STATE_EXPLORE)
            on_enter_explore(self)
        elif current_state == config.STATE_IDLE:
            # 待机 -> 探索
            self.sm.change_state(config.STATE_EXPLORE)
            on_enter_explore(self)
        elif current_state == config.STATE_EXPLORE:
            # 探索 -> 开心反馈
            self.animator.show_face(HAPPY)
            self.motors.nod_yes(150)
    
    def startup_animation(self):
        """启动动画"""
        print("动画: Hello")
        self.display.fill(0)
        self.display.text("Hello!", 40, 20)
        self.display.text("(Init...)", 35, 40)
        self.display.show()
        time.sleep(2)
        
        # 显示开心表情
        print("动画: Face Happy")
        self.animator.show_face(HAPPY)
        # 暂时注释掉电机动作，防止USB供电不足导致重启
        # self.motors.nod_yes(200)
        time.sleep(1)
        
        # 切换到正常表情
        print("动画: Face Normal")
        self.animator.show_face(NORMAL)
        time.sleep(1)
    
    def run(self):
        """主循环"""
        print("启动主循环...")
        
        # 确保电机停止
        self.motors.stop()
        
        # 启动动画
        self.startup_animation()
        
        # 连接 WiFi
        self.display.fill(0)
        self.display.text("Connecting...", 0, 0)
        self.display.show()
        
        try:
            self.ip, is_ap_mode = connect()
            
            # 启动 Web 服务器
            self.web_server = WebServer()
            self.web_server.start()
            
            # 更新显示
            self.display.fill(0)
            if is_ap_mode:
                self.display.text("AP Mode:", 0, 0)
                self.display.text("Wifi: Robot-Core", 0, 16)
                self.display.text(f"IP: {self.ip}", 0, 32)
            else:
                self.display.text("WiFi Connected!", 0, 0)
                self.display.text(f"IP: {self.ip}", 0, 16)
                
            self.display.show()
            time.sleep(3)
            
        except Exception as e:
            print(f"WiFi Error: {e}")
            self.web_server = None
            self.display.fill(0)
            self.display.text("WiFi Error", 0, 0)
            self.display.show()
            time.sleep(2)

        # 进入待机模式
        on_enter_idle(self)
        
        while True:
            try:
                # 检查开关
                if self.check_switch():
                    self.handle_switch_event()
                
                # 处理 Web 请求
                if self.web_server:
                    self.web_server.handle_request(self)
                
                # 更新状态机
                self.sm.update()
                
                # 短暂延时，减少CPU占用
                time.sleep_ms(50)
                
            except KeyboardInterrupt:
                print("程序被中断")
                break
            except Exception as e:
                print(f"错误: {e}")
                time.sleep(1)
        
        # 清理
        self.motors.stop()
        self.display.poweroff()
        print("机器人已关闭")


# 入口点
if __name__ == "__main__":
    robot = Robot()
    robot.run()
