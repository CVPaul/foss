# SSD1306 OLED驱动 (MicroPython)
# 支持128x64 I2C OLED显示屏

from micropython import const
import framebuf

# SSD1306命令
SET_CONTRAST = const(0x81)
SET_ENTIRE_ON = const(0xA4)
SET_NORM_INV = const(0xA6)
SET_DISP = const(0xAE)
SET_MEM_ADDR = const(0x20)
SET_COL_ADDR = const(0x21)
SET_PAGE_ADDR = const(0x22)
SET_DISP_START_LINE = const(0x40)
SET_SEG_REMAP = const(0xA0)
SET_MUX_RATIO = const(0xA8)
SET_COM_OUT_DIR = const(0xC0)
SET_DISP_OFFSET = const(0xD3)
SET_COM_PIN_CFG = const(0xDA)
SET_DISP_CLK_DIV = const(0xD5)
SET_PRECHARGE = const(0xD9)
SET_VCOM_DESEL = const(0xDB)
SET_CHARGE_PUMP = const(0x8D)


class SSD1306:
    """SSD1306 OLED显示驱动"""
    
    def __init__(self, width, height, i2c, addr=0x3C):
        self.width = width
        self.height = height
        self.i2c = i2c
        self.addr = addr
        self.pages = height // 8
        
        # 帧缓冲区
        self.buffer = bytearray(self.pages * self.width)
        self.framebuf = framebuf.FrameBuffer(
            self.buffer, self.width, self.height, framebuf.MONO_VLSB
        )
        
        self._init_display()
    
    def _init_display(self):
        """初始化显示屏"""
        init_cmds = [
            SET_DISP | 0x00,          # 关闭显示
            SET_MEM_ADDR, 0x00,       # 水平寻址模式
            SET_DISP_START_LINE | 0x00,
            SET_SEG_REMAP | 0x01,     # 列地址127映射到SEG0
            SET_MUX_RATIO, self.height - 1,
            SET_COM_OUT_DIR | 0x08,   # 扫描方向COM[N-1]到COM0
            SET_DISP_OFFSET, 0x00,
            SET_COM_PIN_CFG, 0x12 if self.height > 32 else 0x02,
            SET_DISP_CLK_DIV, 0x80,
            SET_PRECHARGE, 0xF1,
            SET_VCOM_DESEL, 0x30,
            SET_CONTRAST, 0xFF,
            SET_ENTIRE_ON,
            SET_NORM_INV,
            SET_CHARGE_PUMP, 0x14,    # 启用电荷泵
            SET_DISP | 0x01,          # 开启显示
        ]
        
        for cmd in init_cmds:
            self._write_cmd(cmd)
    
    def _write_cmd(self, cmd):
        """写入命令"""
        self.i2c.writeto(self.addr, bytes([0x80, cmd]))
    
    def _write_data(self, data):
        """写入数据"""
        self.i2c.writeto(self.addr, b'\x40' + data)
    
    def show(self):
        """刷新显示"""
        self._write_cmd(SET_COL_ADDR)
        self._write_cmd(0)
        self._write_cmd(self.width - 1)
        self._write_cmd(SET_PAGE_ADDR)
        self._write_cmd(0)
        self._write_cmd(self.pages - 1)
        self._write_data(self.buffer)
    
    def fill(self, color):
        """填充屏幕"""
        self.framebuf.fill(color)
    
    def pixel(self, x, y, color=1):
        """设置像素"""
        self.framebuf.pixel(x, y, color)
    
    def text(self, string, x, y, color=1):
        """显示文字"""
        self.framebuf.text(string, x, y, color)
    
    def line(self, x1, y1, x2, y2, color=1):
        """画线"""
        self.framebuf.line(x1, y1, x2, y2, color)
    
    def hline(self, x, y, w, color=1):
        """水平线"""
        self.framebuf.hline(x, y, w, color)
    
    def vline(self, x, y, h, color=1):
        """垂直线"""
        self.framebuf.vline(x, y, h, color)
    
    def rect(self, x, y, w, h, color=1):
        """矩形框"""
        self.framebuf.rect(x, y, w, h, color)
    
    def fill_rect(self, x, y, w, h, color=1):
        """填充矩形"""
        self.framebuf.fill_rect(x, y, w, h, color)
    
    def ellipse(self, cx, cy, rx, ry, color=1, fill=False):
        """椭圆 (使用Bresenham算法)"""
        x = 0
        y = ry
        rx2 = rx * rx
        ry2 = ry * ry
        tworx2 = 2 * rx2
        twory2 = 2 * ry2
        px = 0
        py = tworx2 * y
        
        # 绘制初始点
        self._ellipse_points(cx, cy, x, y, color, fill)
        
        # 区域1
        p = round(ry2 - (rx2 * ry) + (0.25 * rx2))
        while px < py:
            x += 1
            px += twory2
            if p < 0:
                p += ry2 + px
            else:
                y -= 1
                py -= tworx2
                p += ry2 + px - py
            self._ellipse_points(cx, cy, x, y, color, fill)
        
        # 区域2
        p = round(ry2 * (x + 0.5) ** 2 + rx2 * (y - 1) ** 2 - rx2 * ry2)
        while y > 0:
            y -= 1
            py -= tworx2
            if p > 0:
                p += rx2 - py
            else:
                x += 1
                px += twory2
                p += rx2 - py + px
            self._ellipse_points(cx, cy, x, y, color, fill)
    
    def _ellipse_points(self, cx, cy, x, y, color, fill):
        """绘制椭圆对称点"""
        if fill:
            self.hline(cx - x, cy + y, 2 * x + 1, color)
            self.hline(cx - x, cy - y, 2 * x + 1, color)
        else:
            self.pixel(cx + x, cy + y, color)
            self.pixel(cx - x, cy + y, color)
            self.pixel(cx + x, cy - y, color)
            self.pixel(cx - x, cy - y, color)
    
    def blit(self, buf, x, y):
        """位图复制"""
        self.framebuf.blit(buf, x, y)
    
    def contrast(self, value):
        """设置对比度 (0-255)"""
        self._write_cmd(SET_CONTRAST)
        self._write_cmd(value)
    
    def invert(self, invert):
        """反转显示"""
        self._write_cmd(SET_NORM_INV | (invert & 1))
    
    def poweroff(self):
        """关闭显示"""
        self._write_cmd(SET_DISP | 0x00)
    
    def poweron(self):
        """开启显示"""
        self._write_cmd(SET_DISP | 0x01)
