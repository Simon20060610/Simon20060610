![Simon · Embedded Systems & Robotics](assets/scope.svg)

我是 **Simon**。我喜欢把摄像头接到不同的板子上，研究一帧画面怎样变成舵机的转角、屏幕上的轮廓，或一句恰到好处的提醒。

## 从图像到动作

**01　智能车如何过弯**　`C`　`STC32`  
从赛道两侧的边线估算中线，用中线偏差控制舵机转向。编码器反馈轮速，PID 调节电机输出，让内外侧车轮以不同速度过弯。

**02　用 FPGA 实时提取轮廓**　`Verilog`　`Cyclone IV E`  
OV5640 采集视频，SDRAM 缓存图像。硬件流水线用 Sobel 算子提取边缘，再通过 VGA 输出 1280 × 720 画面。

**03　知道何时开口的桌宠**　`Python`　`Raspberry Pi 5`  
摄像头判断座位上有没有人，程序结合日程和当前时间选择提醒内容，再通过语音合成播放。

## 工具箱

| 方向 | 常用技术 |
| --- | --- |
| 固件与控制 | C · STM32 · STC32 · RT-Thread · Keil |
| 数字电路 | Verilog · FPGA · Quartus |
| 视觉与交互 | Python · Linux · Raspberry Pi · PyQt5 |

## 观测记录

<!-- notes:start -->

<details>
<summary>机器人如何找到场上的箱子？</summary>

先在场地图上确定机器人的位置，再从点云里定位箱子。把两者换算到同一坐标系，才能得到机器人需要移动的方向和距离。

</details>

<details>
<summary>怎样排查桌宠没有出声的问题？</summary>

先单独验证摄像头的在座判断，再检查提醒条件是否满足。最后用固定短句测试语音合成和播放，就能把感知、决策和音频故障分开。

</details>

<details>
<summary>一盏呼吸灯需要怎样的 PWM 波形？</summary>

保持周期不变，让占空比逐步增加再减小。每个周期里 LED 点亮的时间随之变化，亮度就会平滑起伏。

</details>

<!-- notes:end -->

<details>
<summary>展开查看 GitHub 贡献统计</summary>

![贡献日历与统计](assets/activity.svg)

</details>
