---
title: "查询受限ACL权限的申请状态"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-provision-api-getaclapplystatus-0000002469246150
fileName: agc-help-provision-api-getaclapplystatus-0000002469246150
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Provisioning API参考"
updated: "2026-10-09 13:46:50"
---
# 查询受限ACL权限的申请状态

#### 功能介绍

此接口用于查询受限ACL权限的申请状态，包含“申请中”和“审核通过”。

申请方式可参见[申请受限ACL权限](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-provision-api-applyacl-0000002502198721)。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS GET |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/provision/v1/user/permission/apply/status |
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

#### 请求示例

```
GET /api/provision/v1/user/permission/apply/status HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 414*******68
Content-Type: application/json
Authorization: Bearer ******
appId: 1******57
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| aclPermissionList | O | [OpenApplyPermissionStatusInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-provision-api-data-applypermissionstatus-0000002502126131) | 受限ACL权限的申请状态列表。 |

#### 响应示例

```
{
  "aclPermissionList": [
    {
      "name": "ohos.permission.********",
      "status": 0
    }
  ]
}
```
