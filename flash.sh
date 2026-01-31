#!/bin/bash
# FOSS 桌面机器人 - 固件烧录与代码上传脚本
# 使用前请确保ESP32-C3已通过USB连接

# ============ 配置 ============
# 串口设备（根据实际情况修改）
# macOS 通常是: /dev/cu.usbserial-* 或 /dev/cu.wchusbserial*
# Linux 通常是: /dev/ttyUSB0 或 /dev/ttyACM0
PORT="/dev/cu.usbmodem1101"

# MicroPython固件文件名
FIRMWARE="ESP32_GENERIC_C3-20241129-v1.24.1.bin"

# ============ 步骤1: 安装工具 ============
echo "=== 步骤1: 安装esptool和mpremote ==="
pip install --user esptool mpremote

# ============ 步骤2: 下载固件 ============
echo ""
echo "=== 步骤2: 下载MicroPython固件 ==="
if [ ! -f "$FIRMWARE" ]; then
    curl -O "https://micropython.org/resources/firmware/$FIRMWARE"
else
    echo "固件已存在，跳过下载"
fi

# ============ 步骤3: 擦除Flash ============
echo ""
echo "=== 步骤3: 擦除ESP32-C3 Flash ==="
echo "请按住ESP32-C3上的BOOT按钮，然后按一下RESET按钮"
read -p "准备好后按回车继续..."
python3 -m esptool --chip esp32c3 --port $PORT erase_flash

# ============ 步骤4: 烧录固件 ============
echo ""
echo "=== 步骤4: 烧录MicroPython固件 ==="
echo "请再次按住BOOT按钮并按RESET"
read -p "准备好后按回车继续..."
python3 -m esptool --chip esp32c3 --port $PORT --baud 460800 write_flash -z 0x0 $FIRMWARE

# ============ 步骤5: 上传代码 ============
echo ""
echo "=== 步骤5: 上传机器人代码 ==="
echo "请按一下RESET按钮重启ESP32-C3"
read -p "准备好后按回车继续..."

# 上传所有文件
python3 -m mpremote connect $PORT fs mkdir :drivers 2>/dev/null
python3 -m mpremote connect $PORT fs mkdir :display 2>/dev/null
python3 -m mpremote connect $PORT fs mkdir :behaviors 2>/dev/null
python3 -m mpremote connect $PORT fs mkdir :utils 2>/dev/null
python3 -m mpremote connect $PORT fs mkdir :web 2>/dev/null

python3 -m mpremote connect $PORT fs cp boot.py :boot.py
python3 -m mpremote connect $PORT fs cp config.py :config.py
python3 -m mpremote connect $PORT fs cp main.py :main.py

python3 -m mpremote connect $PORT fs cp drivers/__init__.py :drivers/__init__.py
python3 -m mpremote connect $PORT fs cp drivers/ssd1306.py :drivers/ssd1306.py
python3 -m mpremote connect $PORT fs cp drivers/motor.py :drivers/motor.py

python3 -m mpremote connect $PORT fs cp display/__init__.py :display/__init__.py
python3 -m mpremote connect $PORT fs cp display/faces.py :display/faces.py
python3 -m mpremote connect $PORT fs cp display/animator.py :display/animator.py

python3 -m mpremote connect $PORT fs cp behaviors/__init__.py :behaviors/__init__.py
python3 -m mpremote connect $PORT fs cp behaviors/idle.py :behaviors/idle.py
python3 -m mpremote connect $PORT fs cp behaviors/explore.py :behaviors/explore.py
python3 -m mpremote connect $PORT fs cp behaviors/sleep.py :behaviors/sleep.py

python3 -m mpremote connect $PORT fs cp utils/__init__.py :utils/__init__.py
python3 -m mpremote connect $PORT fs cp utils/state_machine.py :utils/state_machine.py
python3 -m mpremote connect $PORT fs cp utils/wifi.py :utils/wifi.py
python3 -m mpremote connect $PORT fs cp utils/web_server.py :utils/web_server.py

python3 -m mpremote connect $PORT fs cp web/index.html :web/index.html

echo ""
echo "=== 完成! ==="
echo "按RESET按钮重启ESP32-C3，机器人将自动启动"
echo ""
echo "调试提示: 运行以下命令进入REPL交互模式"
echo "  python3 -m mpremote connect $PORT repl"
