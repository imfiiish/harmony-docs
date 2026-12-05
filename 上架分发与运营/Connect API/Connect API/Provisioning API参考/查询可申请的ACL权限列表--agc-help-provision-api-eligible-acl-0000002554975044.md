---
title: "查询可申请的ACL权限列表"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-provision-api-eligible-acl-0000002554975044
fileName: agc-help-provision-api-eligible-acl-0000002554975044
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Provisioning API参考"
updated: "2026-10-09 13:46:49"
---
# 查询可申请的ACL权限列表

#### 功能介绍

此接口用于查询指定APP ID下所有可申请的ACL权限列表。

接口调用者的角色：账号持有者、管理员、APP管理员、开发。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/provision/v1/user/permission/apply/list |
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
| lang | O | String(10) | ACL权限的语言类型。 取值范围： zh：中文 en：英文 ru：俄语 默认值：zh |
| start | O | Integer | 起始页。 最小值：1，表示从第1页开始查询。 默认值：1 |
| pageSize | O | Integer | 每页返回条数。 取值范围：[1,1000] 默认值：10 |

#### 请求示例

```
POST /api/provision/v1/user/permission/apply/list HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 414*******68
Content-Type: application/json
Authorization: Bearer ******
appId: 1******57
{
  "lang": "zh",
  "start": 1,
  "pageSize": 10
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [ConnectRet](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-provision-api-data-connectret-0000002271000693) | 包含返回码及描述信息的结果。 |
| totalCount | O | Integer(32) | 总记录条数。 |
| permissionList | O | List<[Permission](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-provision-api-data-permission-0000002585695085)> | ACL权限信息。 |

#### 响应示例

```
{
  "ret": {
    "code": 0,
    "msg": "OK"
  },
  "totalCount": 1,
  "permissionList": [
    {
      "id": "24*********75",
      "permissionName": "ohos.permission.******",
      "apl": "system_basic",
      "grantType": "system_grant",
      "supportDevice": [
        "PC/2in1"
      ],
      "startApiVersion": "22",
      "permissionLanguages": [
        {
          "language": "zh",
          "desc": "允许应用****"
        }
      ]
    }
  ]
}
```
