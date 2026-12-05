---
title: "在HarmonyOS 开发者中心人工送检"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-riskcontrol-agc-0000002304504622
fileName: games-gamemme-riskcontrol-agc-0000002304504622
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 内容检测"
updated: "2026-10-26 08:59:08"
---
# 在HarmonyOS 开发者中心人工送检

除自动送检方式外，游戏多媒体服务还提供了在HarmonyOS 开发者中心进行人工送检的方式，支持手动批量上传文本消息聊天内容进行内容检测。

#### 前提条件

您已[开启内容检测](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-console-servicemanagement-0000002338391901#section17288256144510)功能。

#### 操作步骤

1. 选择“RTM实时信令”服务类型，点击“上传聊天记录”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/Zy6-bzBSQm6efcHdp7Lbog/zh-cn_image_0000002510954548.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BB81926F43BDAA08354DD2502E4B35B051B3A89D5A7B49895AD1D2CD8FD1A78)
2. 点击“上传文档模板”下载模板，并按照模板填写相关内容后保存。
  - 当前，批量上传聊天记录仅支持.csv文件格式，请将已填写好的文档模板保存为.csv文件格式。
  - 由于csv模板在编辑时，纯数字信息超过11（不含）位时，会自动转换成科学计数格式（例如输入123456789102，则会自动转换成1.23457E+11），造成数据失真，建议您在每次编辑前全选csv模板内容，并将单元格格式设置为文本格式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/u5ZLKUDVSya5Sihl2woo_w/zh-cn_image_0000002511114552.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=64610D820A2C5B497E6A25C5FF01E87CAC213C09D4EA0ABD29D353F9294794FC)
3. 点击“上传聊天记录”，选择已填写好的文档模板，并点击“上传”。
  批量上传文件最大支持10MB，上传完成后10分钟内即可出具检测报告。
