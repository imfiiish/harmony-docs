---
title: "接入流程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-flowchart-real-time-server-0000002395350533
fileName: gameobe-flowchart-real-time-server-0000002395350533
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > 实时服务器开发指导 > 代码开发"
updated: "2026-10-26 08:59:27"
---
# 接入流程

联机对战实时服务器与客户端的交互主要是以“发消息-监听消息”的方式进行，您需要在实时服务器上实现您自定义的业务逻辑，然后将相关代码托管到实时服务器。当客户端SDK发起相关操作时，联机对战服务器会广播到实时服务器，并可在相关监听中执行您的拓展逻辑（如游戏仲裁、存储数据至缓存中），建议您在实现拓展逻辑的同时进行相应的异常捕获。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/GE9BI1KhTvSSIK-yJi9G5g/zh-cn_image_0000002395350833.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=7655257EC67627B88AE8AD0A246D0D28457072DAFB2E1B315CBB6D78132E862D)
