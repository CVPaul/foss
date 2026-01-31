# 桌面情感陪伴机器人

基于 ESP32-C3 + MicroPython 的桌面情感陪伴机器人驱动程序。

## 硬件配置

| 组件 | 型号/规格 |
|------|----------|
| 主控板 | ESP32-C3开发板 |
| 电机驱动 | L298N模块 |
| 电机 | 蜗杆减速电机 1217-N20 × 2 |
| 显示屏 | 0.96寸OLED (I2C, SSD1306) |
| 电源 | 14250锂电池 + Type-C充电 |

## 引脚连接

| 功能 | GPIO |
|------|------|
| OLED SDA | GPIO8 |
| OLED SCL | GPIO9 |
| 左电机 IN1 | GPIO2 |
| 左电机 IN2 | GPIO3 |
| 右电机 IN1 | GPIO4 |
| 右电机 IN2 | GPIO5 |
| 微型开关 | GPIO10 |

## 快速开始

### 1. 安装MicroPython固件

```bash
# 安装esptool
pip install --user esptool

# 擦除flash
esptool.py --chip esp32c3 --port /dev/ttyUSB0 erase_flash

# 烧录MicroPython固件
esptool.py --chip esp32c3 --port /dev/ttyUSB0 write_flash -z 0x0 esp32c3-micropython.bin
```

### 2. 上传代码

```bash
# 安装mpremote
pip install --user mpremote

# 修改 config.py 设置 WiFi 账号密码
# WIFI_SSID = "your_wifi"
# WIFI_PASSWORD = "your_password"

# 上传所有文件
mpremote connect /dev/ttyUSB0 cp -r . :
```

## Web 控制面板

机器人启动后会自动尝试连接配置的 WiFi：
- **连接成功**：OLED 屏幕显示 `WiFi Connected!` 和 IP 地址
- **连接失败**：自动开启热点模式，屏幕显示 `AP Mode: Robot-Core`，IP 为 `192.168.4.1`

<div align="center">

### 🎮 控制面板预览

```
┌────────────────────────────────┐
│      🤖 Robot Control          │
├────────────────────────────────┤
│                                │
│            [ ⬆️ ]              │
│                                │
│     [ ⬅️ ] [ ⏹️ ] [ ➡️ ]       │
│                                │
│            [ ⬇️ ]              │
│                                │
├────────────────────────────────┤
│  Mode                          │
│  [ 🔍 Start Explore ]          │
├────────────────────────────────┤
│  Expressions                   │
│  [😐] [😊] [😢]                │
│  [😠] [😴] [😲]                │
└────────────────────────────────┘
```

</div>

### 使用方法

1. **连接网络**
   - 如果显示 IP 地址（如 `192.168.1.x`）：确保手机/电脑连接同一 WiFi
   - 如果显示 `AP Mode`：用手机连接名为 `Robot-Core` 的热点（无密码）

2. **打开控制面板**
   在浏览器输入屏幕显示的 IP 地址

3. **控制功能**
   - **方向控制**：前进、后退、左转、右转（按住移动，松开停止）
   - **表情切换**：Normal、Happy、Sad、Angry、Sleep、Surprised

### 3. 运行

```bash
# 进入REPL
mpremote connect /dev/ttyUSB0 repl

# 在REPL中运行
>>> import main
```

或者重启ESP32，程序会自动运行。

## 功能说明

### 行为模式

| 模式 | 描述 | 触发条件 |
|------|------|----------|
| 待机 | 正常表情，随机眨眼 | 默认模式 |
| 探索 | 四处张望，随机动作 | 按下开关 |
| 睡眠 | 闭眼，呼吸灯效果 | 待机60秒无操作 |

### 表情列表

- `NORMAL` - 正常表情
- `HAPPY` - 开心（眯眼微笑）
- `SAD` - 悲伤
- `ANGRY` - 生气
- `SLEEPY` - 困倦（半闭眼）
- `SLEEPING` - 睡眠（闭眼）
- `SURPRISED` - 惊讶（大眼睛）
- `CURIOUS_LEFT/RIGHT` - 好奇（看向左/右）

## 项目结构

```
desktop_robot/
├── boot.py              # 启动配置（电机安全停止）
├── main.py              # 主程序
├── config.py            # 配置文件（引脚、WiFi等）
├── drivers/
│   ├── ssd1306.py       # OLED驱动
│   └── motor.py         # 电机驱动
├── display/
│   ├── faces.py         # 表情定义
│   └── animator.py      # 动画引擎
├── behaviors/
│   ├── idle.py          # 待机模式
│   ├── explore.py       # 探索模式
│   └── sleep.py         # 睡眠模式
├── utils/
│   ├── state_machine.py # 状态机
│   ├── wifi.py          # WiFi连接/热点模块
│   └── web_server.py    # HTTP服务器
└── web/
    └── index.html       # 控制面板页面
```

## 自定义

### 修改引脚

编辑 `config.py` 中的引脚定义：

```python
PIN_SDA = 8   # I2C数据线
PIN_SCL = 9   # I2C时钟线
# ...
```

### 添加新表情

在 `display/faces.py` 中添加：

```python
MY_FACE = Face(
    left_eye=Eye(width=20, height=24),
    right_eye=Eye(width=20, height=24),
    mouth=Mouth(width=20, height=4, curve=2),
    name='my_face'
)
```

### 添加新行为

- [x] WiFi 远程控制（Web 控制面板）
- [ ] 麦克风（语音识别）
- [ ] 摄像头（人脸检测）
- [ ] 蓝牙手机 展

预留接口，方便后续添加：
- 麦克风（语音识别）
- 摄像头（人脸检测）
- WiFi远程控制
- 蓝牙手机App

## License

MIT
