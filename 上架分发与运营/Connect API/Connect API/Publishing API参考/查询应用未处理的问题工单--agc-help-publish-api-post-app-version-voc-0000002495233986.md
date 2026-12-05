---
title: "查询应用未处理的问题工单"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-post-app-version-voc-0000002495233986
fileName: agc-help-publish-api-post-app-version-voc-0000002495233986
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考"
updated: "2026-10-09 13:46:50"
---
# 查询应用未处理的问题工单

#### 功能介绍

此接口用于查询HarmonyOS应用/元服务未处理的问题工单。

调用本接口前必须保证应用软件包已经上传。

接口调用者的角色：账号持有者、管理员、APP管理员、开发。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/publish/v1/app-voc/version-voc |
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
| vocId | O | String(32) | 工单ID。 |
| vocDesc | O | String(255) | 工单描述。 |
| pageNo | M | Integer(32) | 当前页。 最小值：1 |
| pageSize | M | Integer(32) | 每页数量。 最大值：100 |

#### 请求示例

```
POST /api/publish/v1/app-voc/version-voc HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 414*******68
Content-Type: application/json; 
Authorization: Bearer *****
appId: 1******57
{
  "vocId": "18******24",
  "vocDesc": "vocDesc",
  "pageNo": 1,
  "pageSize": 100
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [ConnectRet](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-connectret-0000002271160589) | 包含返回码及描述信息的结果。 |
| total | O | Integer(32) | 未处理的问题工单总条数。 |
| appVocs | O | List<[VersionVoc](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-versionvoc-0000002495156924)> | 未处理的问题工单详情。 |

#### 响应示例

```
{
  "ret": {
    "code": 0,
    "msg": "success"
  },
  "total": 1,
  "appVocs": [
    {
      "versionId": "10*****528",
      "packageId": "1573*******5952",
      "vocId": "18******24"
    }
  ]
}
```
