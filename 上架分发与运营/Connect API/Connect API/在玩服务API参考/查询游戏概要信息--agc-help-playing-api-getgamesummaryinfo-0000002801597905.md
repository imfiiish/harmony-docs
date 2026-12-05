---
title: "查询游戏概要信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-playing-api-getgamesummaryinfo-0000002801597905
fileName: agc-help-playing-api-getgamesummaryinfo-0000002801597905
lang: cn
section: "上架分发与运营 > Connect API > Connect API > 在玩服务API参考"
updated: "2026-11-06 06:08:02"
---
# 查询游戏概要信息

#### 功能介绍

华为游戏服务器调用此接口查询玩家在玩游戏的概要数据，并将信息展示在游戏中心的“在玩”页面上。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 华为游戏服务器 -> 开发者服务器 |
| 性能指标 | TPS>500 |
| 最大响应时间 | <500ms |
| 接口URL | URL由华为运营联系您获取。 |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

Header参数

| 参数 | 是否必选 | 类型 | 说明 |
| --- | --- | --- | --- |
| appId | 是 | String(32) | 游戏在HarmonyOS开发者中心生成的APP ID，获取方法请参见[查看应用基本信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
| timestamp | 是 | String(32) | 当前时间的时间戳，即距离GMT时间1970年1月1号0时0分0秒所差的毫秒数。 |
| nonce | 是 | String(64) | 随机字符串。 |
| sign | 是 | String(1024) | 华为服务器在发送请求时的签名字符串，生成步骤如下： 将Header参数中的appId、timestamp、nonce字段依次拼接成一个待签名的字符串。对待签名字符串使用SHA256WithRSA/PSS算法进行签名。将签名后的字符串经过Base64编码，得到的字符串即为签名字符串。 您需要[获取验签公钥](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides/get-public-key-0000001050164350)，并根据加密算法使用公钥对签名字符串进行验签，验签方法参见[验签机制](#section205561419163916)。 |

#### Body参数

| 参数 | 是否必选 | 类型 | 说明 |
| --- | --- | --- | --- |
| appId | 是 | String(32) | 游戏在HarmonyOS开发者中心生成的APP ID，获取方法请参见[查看应用基本信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
| userId | 是 | String(256) | 华为账号登录游戏后生成的玩家标识。 |
| userIdType | 是 | Integer | 玩家标识类型：1：playerId2：openId3：unionId4：gamePlayerId5：teamPlayerId6：thirdOpenId |
| serverId | 否 | String(32) | 区服ID。 |
| roleId | 否 | String(32) | 角色ID。 |
| lang | 是 | String(20) | 语言，用于获取不同语言的[统计值描述](#ZH-CN_TOPIC_0000002801597905__zh-cn_topic_0000002022225249_zh-cn_topic_0000001850302325_p126594146336)，至少需要支持zh_CN（中文）和en_US（英文）。 |

#### 请求示例

```
POST {接口url} 
Host: xxx 
Content-Type: application/json
headers:
appId: 165***568
timestamp: 1729479182505
nonce: ABC***123
sign： cnVub29i5Y********cndlcXI=
{ 
    "appId": "165***568",
    "userId": "886***126", 
    "userIdType": 4, 
    "serverId": "123456",
    "roleId": "4563971",
    "lang": "zh_CN"
}
```

#### 响应参数

| 参数 | 是否必选 | 类型 | 说明 |
| --- | --- | --- | --- |
| result | 是 | Integer | 操作结果。 0：表示成功1：验签失败2：超时3：业务信息错误31：游戏号不存在94：系统错误95：IO错误96：错误的url97：错误的响应98：参数错误99：其他错误 |
| player | 是 | [PlayerInfo](#ZH-CN_TOPIC_0000002801597905__zh-cn_topic_0000002022225249_zh-cn_topic_0000001850302325_p26732703020) | 游戏玩家信息。 |
| summary | 是 | List<[GameStatistic](#ZH-CN_TOPIC_0000002801597905__zh-cn_topic_0000002022225249_zh-cn_topic_0000001850302325_p1654914113312)> | 游戏统计概要数据。最少需返回3个数据，最多支持7个。 说明： 在返回的概要数据中，前3个数据会展示在游戏头卡上，其他数据在详情页展示，所有数据将根据返回的顺序进行展示。 |
| detailTabs | 是 | List<[GameDetailTab](#ZH-CN_TOPIC_0000002801597905__zh-cn_topic_0000002022225249_zh-cn_topic_0000001850302325_p561311162041)> | 详情Tab页。 |

**PlayerInfo**

| 参数名称 | 是否必选 | 参数类型 | 描述 |
| --- | --- | --- | --- |
| id | 是 | String(256) | 游戏生成的玩家ID。 |
| name | 是 | String(128) | 昵称。 |
| avatar | 是 | String(256) | 头像的URL。头像图片支持jpg、jpeg、bmp、png格式，URL需要携带**图片的后缀**，并且图片地址需要https格式，例如https://test.abc.com/testPath/test.**png**。 |
| avatarExt | 是 | [AvatarExt](#ZH-CN_TOPIC_0000002801597905__zh-cn_topic_0000002022225249_zh-cn_topic_0000001850302325_p3525214107) | 头像的额外信息。 |
| level | 否 | [GameLevel](#ZH-CN_TOPIC_0000002801597905__zh-cn_topic_0000002022225249_zh-cn_topic_0000001850302325_p32140253327) | 游戏等级。 |

**AvatarExt**

| **参数名称** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| avatarUpdateTime | 否 | Long | 头像更新时间戳，即距离GMT时间1970年1月1号0时0分0秒所差的毫秒数。 |
| avatarHash | 否 | String(64) | 头像的SHA256值。 注意： avatarUpdateTime与avatarHash二选一，不可都为空。 |

**GameLevel**

| **参数名称** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| idx | 是 | String(128) | 游戏等级的图片资源索引，即上下架游戏资源时的上报值。 |
| name | 是 | String(128) | 等级名称。 |

**GameStatistic**

| **参数名称** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| label | 是 | String(16) | 统计值描述，语言版本应与请求参数中的[lang](#ZH-CN_TOPIC_0000002801597905__zh-cn_topic_0000002022225249_zh-cn_topic_0000001850302325_p43721152163812)参数指定的一致。 说明： 请提前联系华为运营人员商定，例如“赛季胜利”、“MVP”、“无尽最长”等。 |
| value | 是 | String(16) | 统计值数值。 |

**GameDetailTab**

|  |  |  |  |
| --- | --- | --- | --- |
| **参数名称** | **是否必选** | **参数类型** | **描述** |
| title | 是 | String(16) | Tab名称，用于详情页的Tab展示。 |
| type | 是 | Integer | Tab类型： 1：战绩 |

#### 响应示例

```
HTTP/1.1 200 OK 
Content-Type: application/json;charset=UTF-8
{ 
    "result": 0,
    "player": {
        "id": "1231231",
        "name": "小艺123",
        "avatar": "https://picture/avatar/12",
        "level": {
            "idx": "12",
            "name": "倔强青铜"
        },
        "avatarExt": {
            "avatarUpdateTime": 1716973619683,
            "avatarHash": "JASGHD**JAHGSDK"
        }
    },
    "summary": [
        {
            "label": "MVP",
            "value": "66"
        },
        {
            "label": "无尽最长",
            "value": "999"
        }
    ],
    "detailTabs": [
        {
            "title": "战绩",
            "type": 1
        }
    ]
}
```

#### 验签机制

1. 将Header参数中的appId、timestamp、nonce字段依次拼接成一个待验签的字符串。
2. 对待验签字符串使用SHA256WithRSA/PSS算法进行签名。
3. 将签名后的字符串经过Base64编码，得到的字符串与sign字段中的签名字符串进行一致性验证。
  游戏公钥在开通游戏服务后生成，查询方法参见[查询游戏服务信息](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-game-item-store-api-overview-0000002779366007#section204081625185415)。

Java示例代码如下：

```
// 从Header中取出appId，timestamp，nonce，拼接成待签名的字符串
String rawStr = appId + timestamp + nonce;

// 获取验签公钥，具体实现方法由开发者自行决定，此处仅为接口示例
String publicKey = "xxxxxxxxx";

// 验签，BouncyCastleProvider的创建较耗费性能，建议写成单例
byte[] keyBytes = Base64.decodeBase64(publicKey.getBytes(StandardCharsets.UTF_8));
PKCS8EncodedKeySpec pkcs8KeySpec = new PKCS8EncodedKeySpec(keyBytes);
KeyFactory keyFactory = KeyFactory.getInstance("RSA");
PublicKey publicK =  keyFactory.generatePublic(pkcs8KeySpec);
Signature signature = Signature.getInstance("SHA256withRSA/PSS", new BouncyCastleProvider());
signature.initVerify(key);
signature.update(rawStr.getBytes(StandardCharsets.UTF_8));
signature.verify(Base64.decodeBase64(sign)); // sign是Header中的字段，即请求时传递的签名
```
