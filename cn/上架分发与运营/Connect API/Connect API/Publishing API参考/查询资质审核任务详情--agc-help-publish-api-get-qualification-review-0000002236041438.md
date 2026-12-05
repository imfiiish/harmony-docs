---
title: "查询资质审核任务详情"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-get-qualification-review-0000002236041438
fileName: agc-help-publish-api-get-qualification-review-0000002236041438
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考"
updated: "2026-10-09 13:46:50"
---
# 查询资质审核任务详情

#### 功能介绍

此接口用于查询元服务的资质审核任务详情。

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS GET |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/publish/v2/qualification-review-task |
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
| tagIds | M | String(256) | 审核任务包含的标签ID列表，逗号分隔。 |

#### 请求示例

```
GET /api/publish/v2/qualification-review-task?tagIds=30000322 HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 414*******68
Content-Type: application/json
Authorization: Bearer ******
appId: 1******57
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| qualReviewTaskInfos | O | List<[QualReviewTaskInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-qualreviewtaskinfo-0000002271000665)> | 资质审核任务信息列表。 |
| ret | M | [ConnectRet](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-connectret-0000002271160589) | 包含返回码及描述信息的结果。 |

#### 响应示例

```
{
  "qualReviewTaskInfos": [
    {
      "appId": "10******57",
      "tagId": "30000322",
      "taskId": "1******8",
      "isMainTag": 0,
      "state": 0,
      "qualificationInfos": [
        {
          "qualificationCode": "10023",
          "qualificationFileInfos": [
            {
              "objectId": "*******",
              "fileName": "f******e",
              "fileSize": 10,
              "sha256": "0********7"
            }
          ],
          "validityType": 0,
          "startTime": "2024-05-10",
          "expireTime": "2025-05-10"
        }
      ],
      "lastAuditResult": "l*********t",
      "createTime": 1844593505000,
      "updateTime": 1844593505000
    }
  ],
  "ret": {
    "code": 0,
    "msg": "success"
  }
}
```
