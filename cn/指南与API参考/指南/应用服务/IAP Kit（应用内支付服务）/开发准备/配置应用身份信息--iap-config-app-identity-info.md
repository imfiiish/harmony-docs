---
title: "配置应用身份信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/iap-config-app-identity-info
fileName: iap-config-app-identity-info
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > IAP Kit（应用内支付服务） > 开发准备"
updated: "2026-11-30 07:08:21"
---
# 配置应用身份信息

#### bundleName配置

在工程“AppScope/app.json5”下的**bundleName**需要与开发者在应用开发准备中[创建应用](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview#创建应用)时的包名保持一致。

配置内容示例如下：

```
{
  "app": {
    "bundleName": "com.huawei.***.***.demo"
  }
}
```

#### 配置应用身份信息

1. 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，点击“应用管理”，选择目标应用，在“基础信息”页“OAuth 2.0客户端ID（凭据）”栏获取目标应用的**Client ID**。
  - 下图中的APP ID可用于服务器API接口请求。
  - 如果开发者应用的compatibleSdkVersion>=14，则接入IAP Kit不要求开发者[添加公钥指纹](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview#条件必选添加公钥指纹)以及配置应用身份信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/wyLVJVyfRj6iZrhwMVSGbg/zh-cn_image_0000002826512669.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7F26C7FDCFBAEC79237DF114960BBBF45B3B05887E4AFF9763B78F00D5AE0ED)
2. 在工程“entry/src/main/module.json5”的**module**节点增加如下**client_id**属性配置，用于IAP Kit接口的应用身份鉴权。
  ```
  {
    "module":{
      "type": "***",
      "name": "***",
      "description": "***",
      "mainElement": "***",
      "deviceTypes": ["***"],
      "metadata": [
        {
          "name": "client_id",
          "value": "***"
        }
      ]
    }
  }
  ```
