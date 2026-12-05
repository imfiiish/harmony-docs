---
title: "配置Client ID"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/health-configuration-client-id-as
fileName: health-configuration-client-id-as
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > 基础能力开发 > 运动健康 > 开发接入 > 开发准备"
updated: "2026-11-27 07:15:24"
---
# 配置Client ID

1. 登录[HarmonyOS开发者中心](https://developer.huawei.com/consumer/cn/hdc-console#/home/101653523124949886)平台，进入“开发者管理 > ID、证书和Profile > APP ID > 项目管理”，获取客户端ID中的“Client ID"信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/21NqDsJuSH6zTCybry5Dzg/zh-cn_image_0000002825418345.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB0407186929327D2FDFA39782FE0C82000DE66906B0765745193F1461513088)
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
