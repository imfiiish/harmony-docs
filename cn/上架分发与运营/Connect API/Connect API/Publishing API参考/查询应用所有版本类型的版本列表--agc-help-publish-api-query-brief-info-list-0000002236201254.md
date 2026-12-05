---
title: "查询应用所有版本类型的版本列表"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-query-brief-info-list-0000002236201254
fileName: agc-help-publish-api-query-brief-info-list-0000002236201254
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考"
updated: "2026-10-09 13:46:50"
---
# 查询应用所有版本类型的版本列表

#### 功能介绍

此接口用于获取HarmonyOS应用/元服务的所有版本类型（含商用版本和测试版本）的版本列表，帮助开发者了解版本发布状态。

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/publish/v3/version/brief-info/list |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

#### Header

本接口支持使用Service Account方式和API客户端方式，二者区别请参见[获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661)。

**Service Account****方式：**

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer *${JWT}*”。JWT为[通过Service Account方式获取授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section104621343151212)中获取的鉴权令牌。 |
| appId | M | String(32) | 应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |

**API客户端方式：**

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| client_id | M | String | 客户端ID，获取方法参考[创建API客户端](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section103mcpsimp)。 |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer *${access_token}*”。access_token为[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)中获取的access_token。 |
| appId | M | String(32) | 应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |

#### Body

请求Body中使用JSON格式携带查询应用所有版本类型的版本列表，参数如下表所示。

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| packageName | O | String(128) | 应用包名。 说明： **appId**和**packageName**至少传一个。 |
| state | O | String(64) | 版本状态。 多个状态用逗号分隔。 说明： **state**字段的取值请参考**AppInfo**中的[releaseState](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-appinfo-0000002236041454#ZH-CN_TOPIC_0000002748528523__zh-cn_topic_0000002093216050_zh-cn_topic_0000001057964443_p38168214)参数。 |

#### 请求示例

```
POST /api/publish/v3/version/brief-info/list HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41******68
Content-Type: application/json
Authorization: Bearer ******
appId: 1******57
{
    "packageName":"com.xxx.xxx",
    "state":"1"
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [ConnectRet](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-connectret-0000002271160589) | 包含返回码及描述信息的结果。 |
| versionList | M | List<[BriefVersionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-briefversioninfo-0000002271000657)> | 版本信息列表。 |

#### 响应示例

```
{
  "ret": {
    "code": 0,
    "msg": "success"
  },
  "versionList": [
    {
      "versionId": "16***4335",
      "state": 0,
      "lastVersionId": "16***4335",
      "releaseType": 1,
      "releasePhase": 0,
      "updateTime": 1675992294335,
      "testType": 3,
      "packageList": [
        {
          "packageId": "16***4335",
          "versionName": "1.0.0",
          "versionCode": 1000000,
          "buildVersion": "100.100.100"
        }
      ]
    }
  ]
}
```
