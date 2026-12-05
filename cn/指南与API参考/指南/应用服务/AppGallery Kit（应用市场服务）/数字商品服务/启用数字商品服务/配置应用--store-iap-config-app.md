---
title: "配置应用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/store-iap-config-app
fileName: store-iap-config-app
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > AppGallery Kit（应用市场服务） > 数字商品服务 > 启用数字商品服务"
updated: "2026-11-30 07:09:05"
---
# 配置应用

接入数字商品服务前，需要先完成应用的bundleName配置和应用身份信息配置。

#### bundleName配置

工程“AppScope/app.json5”下的**bundleName**需要与开发者在[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)中[创建应用](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview#创建应用)时的包名保持一致。

配置内容示例如下：

```
{
  "app": {
    // bundleName需要与开发者在AppGallery Connect中创建应用时的包名保持一致
    "bundleName": "com.example.appgallery.kit.demo",
    // ...
  }
}
```

#### 配置应用身份信息

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)平台，在“开发与服务”中选择目标项目，通过“项目设置 > 常规 > 应用”获取目标应用的**Client ID**。
  - 下图中的APPID可用于服务器API接口请求。
  - 如果开发者应用的compatibleSdkVersion>=14，则接入IAP Kit不要求开发者[添加公钥指纹](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview#条件必选添加公钥指纹)以及配置应用身份信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/Lo04FBl_SgKOvJ1oU2QcFw/zh-cn_image_0000002798152512.png?HW-CC-KV=V1&HW-CC-Date=20261205T121206Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC9DD3728B864F72836F5011323353B4A0A2915A5386C78B19D3E5F6D2029842)
2. 在工程“entry/src/main/module.json5”的**module**节点增加如下**client_id**属性配置，用于数字商品服务接口的应用身份鉴权。
  ```
  {
    "module": {
      "name": "entry",
      "type": "entry",
      "description": "$string:module_desc",
      "mainElement": "EntryAbility",
      "deviceTypes": [
        "phone",
        "tablet",
        "2in1",
        "tv",
        "car"
      ],
      // ...
      "metadata": [
        // ...
        {
          "name": "client_id",
          "value": "***"
        }
      ]
    }
  }
  ```
