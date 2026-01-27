# 动画引擎
# 负责在OLED上渲染表情和动画

import time
import random


class Animator:
    """表情动画引擎"""
    
    # 屏幕布局常量
    EYE_Y = 20          # 眼睛Y坐标中心
    LEFT_EYE_X = 32     # 左眼X坐标中心
    RIGHT_EYE_X = 96    # 右眼X坐标中心
    MOUTH_Y = 52        # 嘴巴Y坐标中心
    MOUTH_X = 64        # 嘴巴X坐标中心
    
    def __init__(self, display):
        """
        初始化动画器
        
        Args:
            display: SSD1306显示对象
        """
        self.display = display
        self.current_face = None
        self.last_blink_time = time.ticks_ms()
        self.next_blink_interval = random.randint(5000, 15000)  # 5-15秒
    
    def draw_eye(self, cx, cy, eye):
        """
        绘制单个眼睛
        
        Args:
            cx, cy: 眼睛中心坐标
            eye: Eye对象
        """
        w, h = eye.width, eye.height
        
        if eye.shape == 'line':
            # 闭眼 - 画一条线
            self.display.hline(cx - w // 2, cy, w, 1)
        elif eye.shape == 'arc':
            # 弧形眼睛 (开心时)
            self._draw_arc_eye(cx, cy, w, h)
        else:
            # 椭圆形眼睛
            self.display.ellipse(cx, cy, w // 2, h // 2, 1, False)
            
            # 处理眼皮
            if eye.lid_top > 0:
                lid_h = int(h * eye.lid_top / 2)
                self.display.fill_rect(cx - w // 2 - 1, cy - h // 2 - 1, 
                                       w + 2, lid_h + 1, 0)
            
            if eye.lid_bottom > 0:
                lid_h = int(h * eye.lid_bottom / 2)
                self.display.fill_rect(cx - w // 2 - 1, cy + h // 2 - lid_h,
                                       w + 2, lid_h + 2, 0)
            
            # 绘制瞳孔
            pupil_x = cx + eye.pupil_dx
            pupil_y = cy + eye.pupil_dy
            self.display.ellipse(pupil_x, pupil_y, 4, 5, 1, True)
    
    def _draw_arc_eye(self, cx, cy, w, h):
        """绘制弧形眼睛 (开心表情)"""
        # 用弧线代表眯眼微笑
        start_x = cx - w // 2
        end_x = cx + w // 2
        
        for x in range(start_x, end_x + 1):
            # 计算抛物线
            rel_x = (x - cx) / (w / 2)
            y = cy - int((1 - rel_x * rel_x) * h / 2)
            self.display.pixel(x, y, 1)
    
    def draw_mouth(self, cx, cy, mouth):
        """
        绘制嘴巴
        
        Args:
            cx, cy: 嘴巴中心坐标
            mouth: Mouth对象
        """
        w, h = mouth.width, mouth.height
        half_w = w // 2
        
        if mouth.is_open:
            # 张嘴 - 画椭圆
            self.display.ellipse(cx, cy, half_w, h // 2, 1, False)
        else:
            # 闭嘴 - 画弧线
            if mouth.curve == 0:
                # 平直的嘴
                self.display.hline(cx - half_w, cy, w, 1)
            else:
                # 曲线嘴巴
                for x in range(-half_w, half_w + 1):
                    # 抛物线
                    rel_x = x / half_w
                    y_offset = int(mouth.curve * (rel_x * rel_x - 1))
                    self.display.pixel(cx + x, cy - y_offset, 1)
    
    def show_face(self, face, clear=True):
        """
        显示表情
        
        Args:
            face: Face对象
            clear: 是否先清屏
        """
        if clear:
            self.display.fill(0)
        
        # 绘制左眼
        self.draw_eye(self.LEFT_EYE_X, self.EYE_Y, face.left_eye)
        
        # 绘制右眼
        self.draw_eye(self.RIGHT_EYE_X, self.EYE_Y, face.right_eye)
        
        # 绘制嘴巴
        self.draw_mouth(self.MOUTH_X, self.MOUTH_Y, face.mouth)
        
        self.display.show()
        self.current_face = face
    
    def blink(self, duration_ms=150):
        """
        眨眼动画
        
        Args:
            duration_ms: 眨眼持续时间(毫秒)
        """
        from display.faces import BLINK
        
        if self.current_face is None:
            return
        
        original_face = self.current_face
        
        # 闭眼
        self.show_face(BLINK)
        time.sleep_ms(duration_ms)
        
        # 恢复
        self.show_face(original_face)
    
    def update_blink(self):
        """
        更新眨眼状态 (在主循环中调用)
        返回是否执行了眨眼
        """
        now = time.ticks_ms()
        elapsed = time.ticks_diff(now, self.last_blink_time)
        
        if elapsed >= self.next_blink_interval:
            self.blink()
            self.last_blink_time = now
            self.next_blink_interval = random.randint(5000, 15000)
            return True
        
        return False
    
    def transition(self, from_face, to_face, steps=5, delay_ms=50):
        """
        表情过渡动画 (简单线性插值)
        
        Args:
            from_face: 起始表情
            to_face: 目标表情
            steps: 过渡步数
            delay_ms: 每步延迟
        """
        # 简化版：直接切换
        # 未来可以实现更复杂的插值动画
        self.show_face(to_face)
    
    def look_around(self):
        """
        四处张望动画
        """
        from display.faces import CURIOUS_LEFT, CURIOUS_RIGHT, NORMAL
        
        original = self.current_face or NORMAL
        
        # 看左边
        self.show_face(CURIOUS_LEFT)
        time.sleep_ms(500)
        
        # 看右边
        self.show_face(CURIOUS_RIGHT)
        time.sleep_ms(500)
        
        # 恢复
        self.show_face(original)
