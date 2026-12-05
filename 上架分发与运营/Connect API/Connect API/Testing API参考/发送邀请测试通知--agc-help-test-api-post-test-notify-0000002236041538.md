---
title: "发送邀请测试通知"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-test-api-post-test-notify-0000002236041538
fileName: agc-help-test-api-post-test-notify-0000002236041538
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Testing API参考"
updated: "2026-10-09 13:46:50"
---
# 发送邀请测试通知

#### 功能介绍

此接口用于给内外部群组的测试用户发送邀请测试的通知。

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

“内部群组”为AppTest专属能力，如果您希望体验此能力，但您的应用尚未切换为AppTest邀请测试，可以通过[在线工单系统](https://developer.huawei.com/consumer/cn/support/feedback/#/?channel=ICS0000)与我们联系。工单“问题分类”请选择“上架与运营-应用市场-应用测试”，并在“问题描述”中提供您的开发者名称、开发者ID、应用名称、APP ID。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/publish/v1/test/user/action/notify |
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

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| groupId | M | String(32) | 测试群组ID。 |
| testerIds | M | List<String(32)> | 需要通知的测试用户ID。 数组长度不超过10000。 |

#### 请求示例

```
POST /api/publish/v2/test/user/action/notify HTTP/1.1 
Host: connect-api.cloud.huawei.com 
client_id: 4141******68 
Content-Type: application/json 
Authorization: Bearer ******* 
appId: 6917********65
{
  "groupId": "76********08",
  "testerIds": [
    "41*****45"
  ]
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [ConnectRet](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-test-api-data-connectret-0000002272455641) | 包含返回码及描述信息的结果。 |

#### 响应示例

```
{
    "ret": {
        "code": 0,
        "msg": "success"
    }
}
```
