# FOSS 桌面情感陪伴机器人 - 开发计划

## 硬件配置
- ESP32-C3开发板
- L298N电机驱动模块
- 0.96寸OLED显示屏 (I2C)
- 蜗杆减速电机 1217-N20 × 2
- 14250锂电池 + Type-C充电
- 微型开关

## 开发进度

### Phase 1: 项目结构与基础驱动
- [x] 创建项目目录结构
- [x] 实现OLED显示屏驱动 (SSD1306 I2C) → `drivers/ssd1306.py`
- [x] 实现L298N电机驱动控制 → `drivers/motor.py`
- [x] 实现微型开关输入检测 → 集成在 `main.py`

**完成时间**: 2026-01-27
**备注**: 所有驱动语法检查通过

---

### Phase 2: 表情系统
- [x] 设计表情数据结构（眼睛、嘴巴）→ `display/faces.py`
- [x] 实现基础表情（正常、开心、困、惊讶）
- [x] 实现表情过渡动画 → `display/animator.py`
- [x] 实现眨眼动画

**完成时间**: 2026-01-27
**备注**: 8种预定义表情，支持参数化配置

---

### Phase 3: 行为模式
- [x] 实现"探索"模式 → `behaviors/explore.py`
- [x] 实现"睡眠"模式 → `behaviors/sleep.py`
- [x] 实现"待机"模式 → `behaviors/idle.py`

**完成时间**: 2026-01-27
**备注**: 三个模式通过状态机切换

---

### Phase 4: 主程序整合
- [x] 实现状态机管理 → `utils/state_machine.py`
- [x] 整合所有模块 → `main.py`
- [x] 预留WiFi配置接口

**完成时间**: 2026-01-27
**备注**: 主程序约150行，包含启动动画和中断处理

---

### Phase 5: 验证与测试
- [x] Python语法检查通过
- [x] 固件烧录与代码上传完成
- [ ] 硬件OLED显示测试
- [ ] 硬件电机控制测试
- [ ] 完整功能测试

**状态**: 代码已就绪，准备进行硬件联调

---

### Phase 6: 后续扩展 (预留)
- [ ] 麦克风语音识别
- [ ] 摄像头人脸检测
- [ ] WiFi远程控制
- [ ] 蓝牙手机App

---

## 文件清单

| 文件 | 状态 | 说明 |
|------|------|------|
| `config.py` | ✅ | 引脚配置 |
| `main.py` | ✅ | 主程序 |
| `boot.py` | ✅ | 启动配置 |
| `drivers/ssd1306.py` | ✅ | OLED驱动 |
| `drivers/motor.py` | ✅ | 电机驱动 |
| `display/faces.py` | ✅ | 表情数据 |
| `display/animator.py` | ✅ | 动画引擎 |
| `behaviors/idle.py` | ✅ | 待机行为 |
| `behaviors/explore.py` | ✅ | 探索行为 |
| `behaviors/sleep.py` | ✅ | 睡眠行为 |
| `utils/state_machine.py` | ✅ | 状态机 |
| `README.md` | ✅ | 使用说明 |

---

## 下一步行动

1. 安装开发工具: `pip install --user esptool mpremote`
2. 下载MicroPython固件并烧录到ESP32-C3
3. 上传代码进行硬件测试
4. 根据实际表现调整参数
