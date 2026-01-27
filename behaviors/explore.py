# 探索模式

import time
import random
from display.faces import CURIOUS_LEFT, CURIOUS_RIGHT, HAPPY, SURPRISED
import config


# 探索动作序列
EXPLORE_ACTIONS = [
    'look_left',
    'look_right', 
    'nod',
    'shake',
    'surprise',
    'happy',
]


def explore_handler(robot, elapsed_ms):
    """
    探索模式处理函数
    
    Args:
        robot: Robot实例
        elapsed_ms: 当前状态已持续时间(毫秒)
    
    Returns:
        新状态或None
    """
    # 检查是否超时
    if elapsed_ms > config.EXPLORE_DURATION * 1000:
        return config.STATE_IDLE
    
    # 随机执行动作
    if random.random() < 0.1:  # 10%概率执行动作
        _do_random_action(robot)
    
    # 持续眨眼
    robot.animator.update_blink()
    
    return None


def _do_random_action(robot):
    """执行随机探索动作"""
    action = random.choice(EXPLORE_ACTIONS)
    
    if action == 'look_left':
        robot.animator.show_face(CURIOUS_LEFT)
        robot.motors.turn_left()
        time.sleep_ms(300)
        robot.motors.stop()
        
    elif action == 'look_right':
        robot.animator.show_face(CURIOUS_RIGHT)
        robot.motors.turn_right()
        time.sleep_ms(300)
        robot.motors.stop()
        
    elif action == 'nod':
        robot.animator.show_face(HAPPY)
        robot.motors.nod_yes(200)
        
    elif action == 'shake':
        robot.motors.shake_no(200)
        
    elif action == 'surprise':
        robot.animator.show_face(SURPRISED)
        time.sleep_ms(500)
        
    elif action == 'happy':
        robot.animator.show_face(HAPPY)
        time.sleep_ms(500)


def on_enter_explore(robot):
    """进入探索模式"""
    robot.animator.show_face(CURIOUS_LEFT)
    # 表示"醒来"的动作
    robot.motors.nod_yes(150)
