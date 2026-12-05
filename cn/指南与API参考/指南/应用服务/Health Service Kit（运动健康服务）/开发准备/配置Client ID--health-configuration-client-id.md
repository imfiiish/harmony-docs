---
title: "配置Client ID"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-configuration-client-id
fileName: health-configuration-client-id
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 开发准备"
updated: "2026-11-30 07:08:09"
---
# 配置Client ID

1. 登录[HarmonyOS开发者中心](https://developer.huawei.com/consumer/cn/hdc-console#/home/101653523124949886)平台，进入“开发者管理 > ID、证书和Profile > APP ID > 项目管理”，获取客户端ID中的“Client ID"信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/YpGm4dKuR2-8rQEFQfiJTw/zh-cn_image_0000002798152662.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=004FA1AC56A4FB389595E9361B92C5A8C713FECB0E2E26B7565D3621009831A6)
2. 在工程中entry模块的module.json5文件中，新增metadata，配置name为client_id，value为上一步获取的Client ID的值，如下所示：
  ```
  "module": {
    "name": "xxxx",
    "type": "entry",
    "description": "xxxx",
    "mainElement": "xxxx",
    "deviceTypes": [],
    "pages": "xxxx",
    "abilities": [],
    "metadata": [
      {
        "name": "client_id",
        "value": "xxxxxx"
      }
    ]
  }
  ```
