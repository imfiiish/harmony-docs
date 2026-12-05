---
title: "配置Client ID"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/configuration_client_id
fileName: configuration_client_id
lang: cn
section: "指南与API参考 > 指南 > 系统 > 硬件 > Wear Engine Kit（穿戴服务） > 手机侧应用开发 > 接入准备"
updated: "2026-11-30 07:15:08"
---
# 配置Client ID

1. 登录[HarmonyOS开发者中心](https://developer.huawei.com/consumer/cn/hdc-console#/home/101653523124949886)平台，进入“开发者管理 > ID、证书和Profile > APP ID > 项目管理”，获取客户端ID中的"Client ID"信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/b0RPxESBREGCaEMt_Ah7yw/zh-cn_image_0000002826512139.png?HW-CC-KV=V1&HW-CC-Date=20261205T121157Z&HW-CC-Expire=31536000000&HW-CC-Sign=C07F20F353BC0F4D341780B495CE66F7A14232C9F8EB4FECA268B2512014BC9F)
2. 在工程中entry模块的module.json5文件中，新增metadata，配置name为client_id，value为上一步获取的Client ID的值，如下所示：
  ```
  {
    "module": {
      "name": "xxxx",
      "type": "entry",
      "description": "xxxx",
      "mainElement": "xxxx",
      "deviceTypes": [],
      "pages": "xxxx",
      "abilities": [],
      "metadata": [
        // 配置如下信息
        {
          "name": "client_id",
          "value": "xxxxxx"
        }
      ]
    }
  }
  ```
