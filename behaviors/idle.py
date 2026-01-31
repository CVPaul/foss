# 待机模式

import time
import random
from display.faces import NORMAL
import config


def idle_handler(robot, elapsed_ms):
    """
    待机模式处理函数
    
    Args:
        robot: Robot实例
        elapsed_ms: 当前状态已持续时间(毫秒)
    
    Returns:
        新状态或None
    """
    # 检查手动表情是否超时
    if getattr(robot, 'manual_face', False):
        timeout = getattr(robot, 'manual_face_timeout', 0)
        if time.ticks_diff(time.ticks_ms(), timeout) > 0:
            # 超时，恢复正常表情
            robot.manual_face = False
            robot.animator.show_face(NORMAL)
    
    # 只有非手动模式时才自动切换表情
    if not getattr(robot, 'manual_face', False):
        if robot.animator.current_face != NORMAL:
            robot.animator.show_face(NORMAL)
    
    # 随机眨眼
    robot.animator.update_blink()
    
    # 禁用随机移动，避免干扰手动控制
    # if random.random() < 0.01:
    #     _small_movement(robot.motors)
    
    # 检查是否应该进入睡眠
    if elapsed_ms > config.IDLE_TO_SLEEP_TIME * 1000:
        return config.STATE_SLEEP
    
    return None


def _small_movement(motors):
    """轻微移动"""
    direction = random.choice(['left', 'right', 'nod'])
    duration = random.randint(50, 150)
    
    if direction == 'left':
        motors.left.forward()
        time.sleep_ms(duration)
        motors.left.stop()
    elif direction == 'right':
        motors.right.forward()
        time.sleep_ms(duration)
        motors.right.stop()
    else:
        motors.nod_yes(duration)


def on_enter_idle(robot):
    """进入待机模式"""
    robot.animator.show_face(NORMAL)
