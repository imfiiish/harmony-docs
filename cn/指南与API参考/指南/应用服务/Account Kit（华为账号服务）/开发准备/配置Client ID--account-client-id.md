---
title: "配置Client ID"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-client-id
fileName: account-client-id
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Account Kit（华为账号服务） > 开发准备"
updated: "2026-11-30 07:08:06"
---
# 配置Client ID

#### 获取Client ID和APP ID

在HarmonyOS 开发者中心的[应用管理](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/app)中，选择对应的应用，在“基础信息 > 基本信息”下，找到Client ID和APP ID。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/a1jk2BxcRTyd0QEuGbuhaQ/zh-cn_image_0000002826512481.png?HW-CC-KV=V1&HW-CC-Date=20261205T121205Z&HW-CC-Expire=31536000000&HW-CC-Sign=027AB88BB47033119AFE2D12572D703C90FDAA34BDA92C4D3A0F33BE4B257085)

#### 确认是否需要配置Client ID

如果上一步获取到的Client ID和APP ID相同，则无需配置Client ID，否则需要按下一步配置Client ID。

#### 配置Client ID

在工程中**entry**模块的module.json5文件中，新增metadata，配置name为client_id，value为上一步获取的Client ID的值，如下所示：

1.若工程中存在多个模块，需要在"type"为"entry"模块中的module.json5文件配置应用的Client ID。

2.请确认获取的Client ID是**应用**Client ID，错配成项目Client ID将导致接口调用报错。

```
"module": {
  "name": "entry",
  "type": "entry",
  "description": "<description>",
  "mainElement": "<mainElement>",
  "deviceTypes": [
  ],
  // ...
  "pages": "$profile:main_pages",
  // ...
  "metadata": [
    // 配置信息如下
    // ...
    {
      "name": "client_id",
      // 将上一步获取到的Client ID赋值给value，请注意不要使用其他方式设置value值
      "value": "xxxxx"
    }
  ]
}
```
