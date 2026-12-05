---
title: "删除测试问题反馈"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-test-api-delete-feedback-0000002634718668
fileName: agc-help-test-api-delete-feedback-0000002634718668
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Testing API参考"
updated: "2026-10-09 13:46:52"
---
# 删除测试问题反馈

#### 功能介绍

此接口用于删除测试问题反馈。

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS DELETE |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/app-test/v1/mgmt/tester-feedback |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

#### Header

本接口支持使用Service Account方式和API客户端方式，区别请参见[获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661)。

**Service Account****方式：**

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer *${JWT}*”。JWT为[通过Service Account方式获取授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section104621343151212)中获取的鉴权令牌。 |

**API客户端方式：**

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| client_id | M | String | 客户端ID，获取方法参考[创建API客户端](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section103mcpsimp)。 |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer *${access_token}*”。access_token为[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)中获取的access_token。 |

#### Body

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| deleteFeedbackRequest | M | [deleteFeedbackRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-deletefeedbackrequest-0000002671009673) | 删除问题反馈请求。 |

#### 请求示例

```
 DELETE /api/app-test/v1/mgmt/tester-feedback HTTP/1.1 
 Host: connect-api.cloud.huawei.com 
 client_id: 4141******68 
 Content-Type: application/json 
 Authorization: Bearer ******* 
 appId:69175*******88965
{
  "delFeedBackInfos": [
    {
      "problemId": "string",
      "testerId": "string"
    }
  ],
  "deleteMode": 1
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| rtnCode | M | Integer | 返回码。 取值范围： 0：成功1：参数校验不通过。2：越权错误。3：并发修改错误。-1：内部异常。 |
| rtnDesc | O | String | 错误描述。 |
| businessCode | O | Integer | 业务错误码，非rtnCode的业务错误码在这个字段返回。 |

#### 响应示例

```
{
  "rtnCode": 0,
  "rtnDesc": "string",
  "businessCode": 0
}
```
