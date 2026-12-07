---
name: sprite-sheet-loop
description: Plan an aligned 4×4 character sprite sheet and convert 16 ordered frames into a stable looping GIF.
---

# 角色图集到循环 GIF

使用已获授权的角色参考与一个动作。先确定 16 帧顺序、关键姿态、可动部位、全局锚点、单帧像素尺寸、背景、帧间隔与准确文字。方案阶段只交付分镜和 [提示词](PROMPT.md)。
- 生成阶段由宿主生成图集。若图集不满足等分或帧间动作失真，重做目标帧或整张图，不把切片当修复。
- 合成阶段按 4×4 等分，从左到右、从上到下提取 16 帧。以同一裁框、同一原点与同一缩放参数处理所有帧；需要时以统一字体后排文字。
- 导出循环 GIF 后解码检查；没有图像处理能力时只交付方案并标注未合成，不声称已生成文件。按 [CHECKLIST.md](CHECKLIST.md) 验收。
