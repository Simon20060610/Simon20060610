![Sunflowers and turquoise rooftops](assets/wallpaper.jpg)

Hi, I’m **Simon**. I write firmware and build robots. My little race car uses a camera to find its way around the track.

## Projects

**Vision-guided car** · `C` `STC32`  
The car finds both edges of the track and steers toward the centerline. Wheel encoders and a PID controller let the outside wheel run faster through a turn.

**Real-time edge detection** · `Verilog` `Cyclone IV E`  
An FPGA buffers video from an OV5640 camera in SDRAM, applies a Sobel filter in hardware, and sends the result to a 720p VGA display.

**Desktop companion** · `Python` `Raspberry Pi 5`  
A camera checks whether I’m at my desk. If I’m there when a reminder is due, the companion reads it aloud.

## Toolbox

| Area | Tools |
| --- | --- |
| Firmware and control | C · STM32 · STC32 · RT-Thread · Keil |
| Digital design | Verilog · FPGA · Quartus |
| Vision and interfaces | Python · Linux · Raspberry Pi · PyQt5 |


<details>
<summary>GitHub activity</summary>

![Contribution calendar and activity totals](assets/activity.svg)

</details>
