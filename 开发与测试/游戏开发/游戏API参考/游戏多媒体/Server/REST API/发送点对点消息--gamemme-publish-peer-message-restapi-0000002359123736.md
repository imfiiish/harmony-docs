---
title: "发送点对点消息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publish-peer-message-restapi-0000002359123736
fileName: gamemme-publish-peer-message-restapi-0000002359123736
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > Server > REST API"
updated: "2026-10-26 08:59:40"
---
# 发送点对点消息

#### 功能介绍

调用此接口向指定玩家发送点对点消息。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器->华为RTM服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/grtm/openapi/rtm/{appId}/peers/message |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

#### Path

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| appId | M | String(32) | 应用ID，获取方法请参见[准备游戏信息](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-gameinformation-0000002304472612)。 |

#### Request Header

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| requestId | M | String | 当前请求的唯一标识。 |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer ${access_token}”。access_token为[获取Token（团队级）](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-obtaintoken-restapi-0000002358963836)中获取的access_token。 |
| client_id | M | String | 客户端ID，获取方法请参见[创建API客户端](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-appendix-api-client-0000002304729552)。 |

#### Request Body

| 参数名称 | 必选(M)/可选(O) | 参数类型 | 参数说明 |
| --- | --- | --- | --- |
| receivers | M | List<String(128)> | 接收点对点消息的玩家openId列表，最多支持50个，每个玩家的openId长度最大为128。 |
| message | M | String | 点对点消息内容，最多支持1024个字符。 |

#### 请求示例

```
POST https://connect-api.cloud.huawei.com/api/grtm/openapi/rtm/{appId}/peers/message
Content-Type: application/json
Authorization: Bearer 1B6F4A44F5AB******A54DB73ECBFD3C90AE35082E8
requestId: 12***789
client_id: 123***67

{
  "receivers": [
    "receiver1"
  ],
  "message": "hello"
}
```

#### 响应参数

| 参数 | 必选(M)/可选(O) | 参数类型 | 说明 |
| --- | --- | --- | --- |
| [ret](#ZH-CN_TOPIC_0000002359123736__p1176072213012) | M | String | 包含返回码及描述信息的JSON字符串，格式为{"code":*retcode*, "msg": "*description*"}。 |

**ret 参数说明**

| 参数 | 必选(M)/可选(O) | 参数类型 | 描述 |
| --- | --- | --- | --- |
| code | M | int | 返回码。 0：消息成功发送到RTM服务器。 1002：requestId重复。 |
| msg | M | string | 描述信息。 |

#### 响应示例

```
{
    "ret": {
        "code": 1002,
        "msg": "repeat request error"
    }
}
```

#### 调用示例

```
String url = "https://connect-api.cloud.huawei.com/api/grtm/openapi/rtm/400617443/channels/message"; 
String clientId = "1167324728260562048";
String token = "eyJraWQiO******INo1BWONahbY";
Unirest.setTimeouts(0, 0);
HttpResponse<String> response = Unirest.post(url)
.header("authorization", "Bearer " + token)
.header("client_id", clientId)
.header("content-type", "application/json")
.header("requestid", String.valueOf(new Random().nextLong()))
.body("{\n  \"receivers\": [\n    \"receiver1\"\n  ],\n  \"message\": \"hello\"\n}")
.asString();
String result = response.getBody();
System.out.println(result);
```
