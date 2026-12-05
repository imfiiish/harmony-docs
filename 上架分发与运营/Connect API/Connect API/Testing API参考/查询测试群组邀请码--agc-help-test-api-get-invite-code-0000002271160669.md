---
title: "查询测试群组邀请码"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-test-api-get-invite-code-0000002271160669
fileName: agc-help-test-api-get-invite-code-0000002271160669
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Testing API参考"
updated: "2026-10-09 13:46:50"
---
# 查询测试群组邀请码

#### 功能介绍

此接口用于邀请测试查询测试群组邀请码信息。

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

若您的应用已切换为“AppTest邀请测试”，无法使用该接口，您可以使用创建[公开链接](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-test-api-create-open-test-link-0000002665117715)接口。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS GET |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/app-test/v1/test-group/invitation-code |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

#### Header

本接口支持使用Service Account方式和API客户端方式，区别请参见[获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661)。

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
| groupId | M | String(32) | 测试群组ID。 |

#### 请求示例

```
 GET /api/app-test/v1/test-group/invitation-code?groupId=76********08 HTTP/1.1 
 Host: connect-api.cloud.huawei.com 
 client_id: 4141******68 
 Content-Type: application/json 
 Authorization: Bearer ******* 
 appId: 6917********65
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| rtnCode | M | String | 返回码。 取值范围： 0：成功 1：参数校验不通过。 2：越权错误。 3： 并发修改错误。 -1：内部异常。 |
| rtnDesc | O | String | 返回码描述信息。 |
| businessCode | O | String | 业务错误码。 |
| invitationCodes | O | [InvitationCodeInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-test-api-data-invitationcodeinfo-0000002237496324) | 邀请码信息。 |

#### 响应示例

```
{
    "rtnCode": 0,
    "invitationCodes": [
        {
            "id": "9800********7c",
            "invitationCode": "4n********nx",
            "startTime": 1715*****000,
            "endTime": 1715*****000,
            "status": 2,
            "invitedNum": 0,
            "waitInviteNum": 100
        },
        {
            "id": "9019********dd",
            "invitationCode": "1y******wl",
            "startTime": 1715****000,
            "endTime": 1715****000,
            "status": 2,
            "invitedNum": 0,
            "waitInviteNum": 100
        },
        {
            "id": "28de********5a",
            "invitationCode": "1P****On",
            "startTime": 1715****000,
            "endTime": 1715****000,
            "status": 2,
            "invitedNum": 0,
            "waitInviteNum": 100
        }
    ]
}
```
