---
title: "分页查询玩家战绩"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-playing-api-getmatchrecords-0000002801757823
fileName: agc-help-playing-api-getmatchrecords-0000002801757823
lang: cn
section: "上架分发与运营 > Connect API > Connect API > 在玩服务API参考"
updated: "2026-11-06 06:08:02"
---
# 分页查询玩家战绩

#### 功能介绍

华为游戏服务器调用此接口分页查询玩家在玩游戏的战绩数据，并将信息展示在游戏中心的“在玩”页面上。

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
| sign | 是 | String(1024) | 华为服务器在发送请求时的签名字符串，生成步骤如下： 将Header参数中的appId、timestamp、nonce字段依次拼接成一个待签名的字符串。对待签名字符串使用SHA256WithRSA/PSS算法进行签名。将签名后的字符串经过Base64编码，得到的字符串即为签名字符串。 您需要[获取验签公钥](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides/get-public-key-0000001050164350)，并根据加密算法使用公钥对签名字符串进行验签，验签方法参见[验签机制](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-playing-api-getgamesummaryinfo-0000002801597905#section205561419163916)。 |

#### Body参数

| 参数 | 是否必选 | 类型 | 说明 |
| --- | --- | --- | --- |
| appId | 是 | String(32) | 游戏在HarmonyOS开发者中心生成的APP ID，获取方法请参见[查看应用基本信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
| userId | 是 | String(256) | 华为账号登录游戏后生成的玩家标识。 |
| userIdType | 是 | Integer | 玩家标识类型： 1：playerId2：openId3：unionId4：gamePlayerId5：teamPlayerId6：thirdOpenId |
| serverId | 否 | String(32) | 区服ID。 |
| roleId | 否 | String(32) | 角色ID。 |
| tag | 否 | String(32) | 分类标签值。 |
| pageNo | 是 | Integer | 页码。起始页码为1。 |
| pageSize | 是 | Integer | 每页数量，默认20个，最大100个。 |
| lang | 是 | String(20) | 语言，用于获取不同语言的[战绩卡片信息](#ZH-CN_TOPIC_0000002801757823__zh-cn_topic_0000001985465938_zh-cn_topic_0000001937309441_p1617824193011)，至少需要支持zh_CN（中文）和en_US（英文）。 |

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
    "userId": "978273948ASKJHAK362",
    "userIdType": 4, 
    "serverId": "123456",
    "roleId": "4563971", 
    "tag": "1",
    "pageNo": 1,
    "pageSize": 20
    "lang": "zh_CN"    
}
```

#### 响应参数

| 参数 | 是否必选 | 类型 | 说明 |
| --- | --- | --- | --- |
| result | 是 | Integer | 操作结果。 0：表示成功1：验签失败2：超时3：业务信息错误31：游戏号不存在94：系统错误95：IO错误96：错误的url97：错误的响应98：参数错误99：其他错误 |
| card | 否 | [BattleRecordCard](#ZH-CN_TOPIC_0000002801757823__zh-cn_topic_0000001985465938_zh-cn_topic_0000001937309441_p26732703020) | 战绩卡片信息，语言版本应与请求参数中的[lang](#ZH-CN_TOPIC_0000002801757823__zh-cn_topic_0000001985465938_zh-cn_topic_0000001937309441_p43721152163812)参数指定的一致。 |

**BattleRecordCard**

| 参数名称 | 是否必选 | 参数类型 | 描述 |
| --- | --- | --- | --- |
| title | 是 | String(16) | 战绩卡片标题，例“最近30天对局”。 |
| data | 否 | [BattleRecordCardData](#ZH-CN_TOPIC_0000002801757823__zh-cn_topic_0000001985465938_zh-cn_topic_0000001937309441_p748751611719) | 战绩卡片数据。 |

**BattleRecordCardData**

| 参数名称 | 是否必选 | 参数类型 | 描述 |
| --- | --- | --- | --- |
| hasNext | 是 | Boolean | 是否还有下一页。 true：是false：否 |
| records | 否 | List<[BattleRecord](#ZH-CN_TOPIC_0000002801757823__zh-cn_topic_0000001985465938_zh-cn_topic_0000001937309441_p32140253327)> | 战绩数据。要求按照倒序时间返回战绩数据，且最多返回100组战绩数据。 |

**BattleRecord**

| **参数名称** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| profile | 是 | String(16) | 战局概要信息，例如：“胜利”、“第一名”。 |
| tagName | 否 | String(16) | 战局标签，例如：“团战模式”。 |
| result | 否 | String(64) | 战局成绩，例如：“6/2/4”，“3298932丨103杀”。 |
| hero | 是 | [GameResource](#ZH-CN_TOPIC_0000002801757823__zh-cn_topic_0000001985465938_zh-cn_topic_0000001937309441_p1654914113312) | 英雄、皮肤或角色的图片资源。 |
| mvp | 否 | [GameResource](#ZH-CN_TOPIC_0000002801757823__zh-cn_topic_0000001985465938_zh-cn_topic_0000001937309441_p1654914113312) | MVP图片资源。 |
| battleTime | 是 | Long | 游戏战局毫秒级时间戳。 |
| achievements | 否 | List<[GameResource](#ZH-CN_TOPIC_0000002801757823__zh-cn_topic_0000001985465938_zh-cn_topic_0000001937309441_p1654914113312)> | 游戏成就图片资源，最多返回10张成就图片。 |

**GameResource**

| **参数名称** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| name | 是 | String(32) | 资源名称。 |
| idx | 是 | String(128) | 资源索引。 |

#### 响应示例

```
HTTP/1.1 200 OK 
Content-Type: application/json;charset=UTF-8
{
    "result": 0,
    "card": {
        "title": "最近对局",
        "data": {
            "hasNext": false,
            "records": [
                {
                    "profile": "第1名",
                    "tagName": "团战模式",
                    "result": "6/2/4",
                    "hero": {
                        "name": "角色名1",
                        "idx": "角色图片索引1"
                    },
                    "mvp": {
                        "name": "mvp资源名称",
                        "idx": "mvp资源图片索引"
                    },
                    "battleTime": 1716970989687,
                    "achievements": [
                        {
                            "name": "五杀",
                            "idx": "五杀图片索引"
                        },
                        {
                            "name": "超神",
                            "idx": "超神图片索引"
                        }
                    ]
                }
            ]
        }
    }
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
