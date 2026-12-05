---
title: "查询域名修改次数/配置上限"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-domain-api-get-domain-config-0000002236201326
fileName: agc-help-domain-api-get-domain-config-0000002236201326
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Domain Management API参考"
updated: "2026-10-09 13:46:46"
---
# 查询域名修改次数/配置上限

#### 功能介绍

此接口用于查询域名修改次数、配置上限等信息。

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 服务器域名配置约束与限制

- 同一个元服务每个自然月服务器域名修改次数，默认为50次。
- 单项服务器域名配置数量最多不超过200个。
- 域名只支持HTTPS和WSS协议。
- 域名不能使用IP地址或localhost。
- 不可配置全局禁止清单内的域名。

#### 业务域名配置约束与限制

- 同一个元服务每个自然月业务域名修改次数，默认为50次。
- 同一个APPID下，最多支持配置100个业务域名；同一个业务域名最多可配置100个APPID。
- 域名只支持HTTPS协议。
- 域名不能使用IP地址或localhost。
- 网页内iframe的域名也需要配置。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS GET |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/dms/domain-manage/v1/app/domain/config |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

#### Header

本接口支持使用Service Account方式和API客户端方式，二者区别请参见[获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661)。

**Service Account****方式：**

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer *${JWT}*”。JWT为[通过Service Account方式获取授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section104621343151212)中获取的鉴权令牌。 |

**API客户端方式：**

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| client_id | M | String | 客户端ID，获取方法参考[创建API客户端](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section103mcpsimp)。 |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer *${access_token}*”。access_token为[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)中获取的access_token。 |

#### Query

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| appId | M | String(32) | 元服务的应用ID。 |

#### 请求示例

```
 GET /api/dms/domain-manage/v1/app/domain/config?appId=10*****57 HTTP/1.1 
 Host: connect-api.cloud.huawei.com 
 client_id: 4141******68 
 Content-Type: application/json 
 Authorization: Bearer *******
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [ConnectRet](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-domain-api-data-connectret-0000002272462489) | 包含返回码及描述信息的结果。 |
| configs | O | List<[AppDomainConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-domain-api-data-appdomainconfig-0000002237503148)> | 元服务的域名配置信息。 |

#### 响应示例

```
{
  "ret": {
    "code": 0,
    "msg": "success"
  },
  "configs": [
    {
      "appId": "string",
      "appName": "string",
      "modifyCounts": 0,
      "serverDomainCounts": 0,
      "businessDomainCounts": 0,
      "updateTime": 0
    }
  ]
}
```
