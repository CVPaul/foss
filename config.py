# 桌面情感陪伴机器人 - 配置文件

# ============ GPIO 引脚配置 ============
# I2C (OLED显示屏)
PIN_SDA = 8
PIN_SCL = 9
I2C_FREQ = 400000
OLED_ADDR = 0x3C

# 电机驱动 (L298N)
PIN_MOTOR_LEFT_IN1 = 2   # 左电机正转
PIN_MOTOR_LEFT_IN2 = 3   # 左电机反转
PIN_MOTOR_RIGHT_IN1 = 4  # 右电机正转
PIN_MOTOR_RIGHT_IN2 = 5  # 右电机反转

# 输入
PIN_SWITCH = 10  # 微型开关 (上拉)

# ============ 显示配置 ============
OLED_WIDTH = 128
OLED_HEIGHT = 64

# ============ 行为参数 ============
# 眨眼间隔 (秒)
BLINK_INTERVAL_MIN = 5
BLINK_INTERVAL_MAX = 15

# 探索模式
EXPLORE_DURATION = 10      # 探索模式持续时间(秒)
EXPLORE_MOVE_INTERVAL = 2  # 动作间隔(秒)

# 睡眠模式
IDLE_TO_SLEEP_TIME = 60    # 待机多久进入睡眠(秒)

# 状态定义
STATE_IDLE = 0      # 待机
STATE_EXPLORE = 1   # 探索
STATE_SLEEP = 2     # 睡眠

# ============ WiFi 配置 ============
WIFI_SSID = "YOUR_WIFI_SSID"      # 请修改为你的WiFi名称
WIFI_PASSWORD = "YOUR_WIFI_PASSWORD"  # 请修改为你的WiFi密码
WEB_PORT = 80
