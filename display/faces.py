# 表情数据定义
# 每个表情由左眼、右眼、嘴巴组成

# 眼睛参数: (x_offset, y_offset, width, height, pupil_x, pupil_y)
# x_offset, y_offset: 相对于眼睛中心的偏移
# width, height: 眼睛大小
# pupil_x, pupil_y: 瞳孔相对于眼睛中心的偏移


class Eye:
    """眼睛数据结构"""
    def __init__(self, width=20, height=24, pupil_dx=0, pupil_dy=0, 
                 lid_top=0, lid_bottom=0, shape='ellipse'):
        """
        Args:
            width: 眼睛宽度
            height: 眼睛高度
            pupil_dx: 瞳孔水平偏移
            pupil_dy: 瞳孔垂直偏移
            lid_top: 上眼皮闭合程度 (0-1, 0=全开, 1=全闭)
            lid_bottom: 下眼皮闭合程度
            shape: 形状 ('ellipse', 'arc', 'line')
        """
        self.width = width
        self.height = height
        self.pupil_dx = pupil_dx
        self.pupil_dy = pupil_dy
        self.lid_top = lid_top
        self.lid_bottom = lid_bottom
        self.shape = shape


class Mouth:
    """嘴巴数据结构"""
    def __init__(self, width=20, height=6, curve=0, is_open=False):
        """
        Args:
            width: 嘴巴宽度
            height: 嘴巴高度
            curve: 弧度 (正=微笑, 负=悲伤, 0=平直)
            is_open: 是否张嘴
        """
        self.width = width
        self.height = height
        self.curve = curve
        self.is_open = is_open


class Face:
    """表情数据"""
    def __init__(self, left_eye, right_eye, mouth, name=''):
        self.left_eye = left_eye
        self.right_eye = right_eye
        self.mouth = mouth
        self.name = name


# ============ 预定义表情 ============

# 正常表情
NORMAL = Face(
    left_eye=Eye(width=20, height=24),
    right_eye=Eye(width=20, height=24),
    mouth=Mouth(width=20, height=4, curve=2),
    name='normal'
)

# 开心表情
HAPPY = Face(
    left_eye=Eye(width=22, height=16, lid_bottom=0.3, shape='arc'),
    right_eye=Eye(width=22, height=16, lid_bottom=0.3, shape='arc'),
    mouth=Mouth(width=28, height=8, curve=8, is_open=True),
    name='happy'
)

# 困倦表情
SLEEPY = Face(
    left_eye=Eye(width=20, height=10, lid_top=0.6),
    right_eye=Eye(width=20, height=10, lid_top=0.6),
    mouth=Mouth(width=16, height=4, curve=0),
    name='sleepy'
)

# 睡眠表情 (闭眼)
SLEEPING = Face(
    left_eye=Eye(width=20, height=2, lid_top=1.0, shape='line'),
    right_eye=Eye(width=20, height=2, lid_top=1.0, shape='line'),
    mouth=Mouth(width=12, height=2, curve=0),
    name='sleeping'
)

# 惊讶表情
SURPRISED = Face(
    left_eye=Eye(width=26, height=30),
    right_eye=Eye(width=26, height=30),
    mouth=Mouth(width=16, height=12, curve=0, is_open=True),
    name='surprised'
)

# 眨眼表情 (用于动画过渡)
BLINK = Face(
    left_eye=Eye(width=20, height=2, lid_top=1.0, shape='line'),
    right_eye=Eye(width=20, height=2, lid_top=1.0, shape='line'),
    mouth=Mouth(width=20, height=4, curve=2),
    name='blink'
)

# 好奇表情 (眼睛看向一侧)
CURIOUS_LEFT = Face(
    left_eye=Eye(width=20, height=24, pupil_dx=-4),
    right_eye=Eye(width=20, height=24, pupil_dx=-4),
    mouth=Mouth(width=16, height=4, curve=1),
    name='curious_left'
)

CURIOUS_RIGHT = Face(
    left_eye=Eye(width=20, height=24, pupil_dx=4),
    right_eye=Eye(width=20, height=24, pupil_dx=4),
    mouth=Mouth(width=16, height=4, curve=1),
    name='curious_right'
)

# 悲伤表情
SAD = Face(
    left_eye=Eye(width=20, height=20, lid_top=0.4, shape='ellipse'),
    right_eye=Eye(width=20, height=20, lid_top=0.4, shape='ellipse'),
    mouth=Mouth(width=20, height=4, curve=-4),
    name='sad'
)

# 生气表情
ANGRY = Face(
    left_eye=Eye(width=20, height=18, lid_top=0.3),
    right_eye=Eye(width=20, height=18, lid_top=0.3),
    mouth=Mouth(width=20, height=4, curve=-2),
    name='angry'
)

# 所有表情列表
ALL_FACES = [NORMAL, HAPPY, SAD, ANGRY, SLEEPY, SLEEPING, SURPRISED, BLINK, 
             CURIOUS_LEFT, CURIOUS_RIGHT]
