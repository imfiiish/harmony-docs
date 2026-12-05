---
title: "新增/更新元服务的域名配置信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-domain-api-post-domain-0000002236041522
fileName: agc-help-domain-api-post-domain-0000002236041522
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Domain Management API参考"
updated: "2026-10-09 13:46:46"
---
# 新增/更新元服务的域名配置信息

#### 功能介绍

此接口用于新增/更新元服务的域名配置信息。

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

新增超过10个业务域名时，建议先调用[预检查业务域名配置](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-domain-api-precheck-0000002295134522)接口确认是否可以新增成功。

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
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/dms/domain-manage/v1/app/domain |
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

#### Query

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| category | M | String(32) | 域名分类。 取值范围： server：服务器域名 business：业务域名 |

#### Body

请求Body中使用JSON格式携带域名信息，参数如下表所示。

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| domains | O | List<[DomainInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-domain-api-data-domaininfo2-0000002273216801)> | 域名全量数据。 集合长度最大3000。 |

#### 请求示例

```
 POST /api/dms/domain-manage/v1/app/domain?category=server HTTP/1.1 
 Host: connect-api.cloud.huawei.com 
 client_id: 4141******68 
 Content-Type: application/json 
 Authorization: Bearer *******
 appId: 10******57
 {
  "domains": [
    {
      "type": "httpRequest",
      "value": "string"
    }
  ]
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [ConnectRet](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-domain-api-data-connectret-0000002272462489) | 包含返回码及描述信息的结果。 |
| invalidDomains | O | List<[DomainInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-domain-api-data-domaininfo-0000002272582405)> | 不合法的域名列表。 当ret不为成功的时候存在。 |

**DomainInfo**

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| type | M | String(32) | 域名类型。 取值范围： httpRequest：httpRequest服务器域名 upload：upload服务器域名 download：download服务器域名 webSocket：webSocket服务器域名 webView：webView业务域名 |
| value | M | String(128) | 域名。 请输入完整的域名。 示例：https://baidu.com:8080。 |
| errorCode | O | Integer(32) | 非法原因错误码。 新增、修改域名时如果域名不合法，返回失败原因，调用接口新增修改域名配置时无需传入。 |
| errorMsg | O | String(128) | 非法原因错误描述。 新增、修改域名时如果域名不合法，返回失败原因，调用接口新增修改域名配置时无需传入。 |

#### 响应示例

```
{
  "ret": {
    "code": 0,
    "msg": "success"
  },
  "invalidDomains": [
    {
      "type": "httpRequest",
      "value": "string",
      "errorCode": 0,
      "errorMsg": "string"
    }
  ]
}
```
