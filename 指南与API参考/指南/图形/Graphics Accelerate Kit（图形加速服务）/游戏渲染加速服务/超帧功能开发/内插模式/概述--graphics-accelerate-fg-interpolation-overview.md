---
title: "概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/graphics-accelerate-fg-interpolation-overview
fileName: graphics-accelerate-fg-interpolation-overview
lang: cn
section: "指南与API参考 > 指南 > 图形 > Graphics Accelerate Kit（图形加速服务） > 游戏渲染加速服务 > 超帧功能开发 > 内插模式"
updated: "2026-11-30 07:05:20"
---
# 概述

超帧内插模式是利用相邻两个真实渲染帧进行超帧计算生成中间的预测帧，即利用第N-1帧和第N帧真实渲染帧预测第N-0.5帧预测帧，如下图所示。由于中间预测帧的像素点通常能在前后两帧中找到对应位置，因此内插模式的预测帧效果较外插模式更优。由于第N帧真实渲染帧需要等待第N-0.5帧预测帧生成并送显后才能最终送显，因此会新增1~2帧的响应时延。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/na1nI0awTiKm2UNqiHZzqg/zh-cn_image_0000002797992512.png?HW-CC-KV=V1&HW-CC-Date=20261205T121204Z&HW-CC-Expire=31536000000&HW-CC-Sign=07AAF584B4EE7C983CA9B8CE5BB531F927D3077FDBAB8AEC3F79D822E4266458)
