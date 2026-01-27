# 睡眠模式

import time
from display.faces import SLEEPY, SLEEPING
import config


def sleep_handler(robot, elapsed_ms):
    """
    睡眠模式处理函数
    
    Args:
        robot: Robot实例
        elapsed_ms: 当前状态已持续时间(毫秒)
    
    Returns:
        新状态或None
    """
    # 睡眠中保持闭眼
    if robot.animator.current_face != SLEEPING:
        robot.animator.show_face(SLEEPING)
    
    # 偶尔呼吸动画 (轻微亮度变化)
    if elapsed_ms % 3000 < 100:  # 每3秒
        _breathing_animation(robot.display)
    
    return None


def _breathing_animation(display):
    """呼吸灯效果"""
    # 简单的对比度变化模拟呼吸
    for i in range(200, 100, -10):
        display.contrast(i)
        time.sleep_ms(50)
    for i in range(100, 200, 10):
        display.contrast(i)
        time.sleep_ms(50)
    display.contrast(255)


def on_enter_sleep(robot):
    """进入睡眠模式"""
    # 先显示困倦
    robot.animator.show_face(SLEEPY)
    time.sleep_ms(1000)
    
    # 然后闭眼
    robot.animator.show_face(SLEEPING)
    
    # 停止所有电机
    robot.motors.stop()


def on_exit_sleep(robot):
    """退出睡眠模式"""
    # 缓慢睁眼
    robot.animator.show_face(SLEEPY)
    time.sleep_ms(500)
