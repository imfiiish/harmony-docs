---
title: "查询资产概要"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-playing-api-getassetsoverview-0000002772358074
fileName: agc-help-playing-api-getassetsoverview-0000002772358074
lang: cn
section: "上架分发与运营 > Connect API > Connect API > 在玩服务API参考"
updated: "2026-11-06 06:08:02"
---
# 查询资产概要

#### 功能介绍

华为游戏服务器调用此接口查询玩家在玩游戏的资产概要数据，并将信息展示在游戏中心的“在玩”页面上。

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
| lang | 是 | String(20) | 语言，用于获取不同语言的[资产概要统计数据](#ZH-CN_TOPIC_0000002772358074__zh-cn_topic_0000002022105729_zh-cn_topic_0000001896629956_p425951173513)和[资产明细数据](#ZH-CN_TOPIC_0000002772358074__zh-cn_topic_0000002022105729_zh-cn_topic_0000001896629956_p1659182115443)，至少需要支持zh_CN（中文）和en_US（英文）。 |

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
    "appId": "135***568",
    "userId": "01***33", 
    "userIdType": 4, 
    "serverId": "123456",
    "roleId": "4563971", 
    "lang": "zh_CN"    
}
```

#### 响应参数

| 参数 | 是否必选 | 类型 | 说明 |
| --- | --- | --- | --- |
| result | 是 | Integer | 操作结果。 0：表示成功1：验签失败2：超时3：业务信息错误31：游戏号不存在94：系统错误95：IO 错误96：错误的url97：错误的响应98：参数错误99：其他错误 |
| profile | 否 | [AssetStatisticCard](#ZH-CN_TOPIC_0000002772358074__zh-cn_topic_0000002022105729_zh-cn_topic_0000001896629956_p26732703020) | 资产概要统计数据，语言版本应与请求参数中的[lang](#ZH-CN_TOPIC_0000002772358074__zh-cn_topic_0000002022105729_zh-cn_topic_0000001896629956_p43721152163812)参数指定的一致。 |
| assets | 否 | List<[AssetCard](#ZH-CN_TOPIC_0000002772358074__zh-cn_topic_0000002022105729_zh-cn_topic_0000001896629956_p1654914113312)> | 资产明细数据，最多返回20组资产数据。语言版本应与请求参数中的[lang](#ZH-CN_TOPIC_0000002772358074__zh-cn_topic_0000002022105729_zh-cn_topic_0000001896629956_p43721152163812)参数指定的一致。 |

**AssetStatisticCard**

| 参数名称 | 是否必选 | 参数类型 | 描述 |
| --- | --- | --- | --- |
| title | 是 | String(16) | 统计面板的标题，例如“资产概览”。 |
| data | 是 | List<[GameStatistic](#ZH-CN_TOPIC_0000002772358074__zh-cn_topic_0000002022105729_zh-cn_topic_0000001896629956_p32140253327)> | 统计值，最多返回20组数据。 说明： 请提前联系华为运营人员商定。 |

**GameStatistic**

| **参数名称** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| label | 是 | String(16) | 统计值描述。 |
| value | 是 | String(16) | 统计值数值。 |

**AssetCard**

| **参数名称** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| title | 是 | String(16) | 资产卡名称，例如：“皮肤收集”。 |
| layout | 是 | [CardLayout](#ZH-CN_TOPIC_0000002772358074__zh-cn_topic_0000002022105729_zh-cn_topic_0000001896629956_p8651388497) | 卡片分布信息。 |
| data | 是 | [AssetCardData](#ZH-CN_TOPIC_0000002772358074__zh-cn_topic_0000002022105729_zh-cn_topic_0000001896629956_p22180319491) | 卡片数据信息。 |

**CardLayout**

| **参数名称** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| hasMore | 是 | Boolean | 是否有更多页面。 true：是false：否 |
| lineNum | 是 | Integer | 行数。 |
| columnNum | 是 | Integer | 列数。 |

**AssetCardData**

| **参数名称** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| profile | 是 | [AssetProfile](#ZH-CN_TOPIC_0000002772358074__zh-cn_topic_0000002022105729_zh-cn_topic_0000001896629956_p9411155316493) | 资产概要信息。 |
| details | 是 | List<[GameResource](#ZH-CN_TOPIC_0000002772358074__zh-cn_topic_0000002022105729_zh-cn_topic_0000001896629956_p5230161455020)> | 资产明细数据，最多返回20组资产数据。 |

**AssetProfile**

| **参数名称** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| assetType | 是 | String | 资产类型（可用于查询资产明细）。 |
| categories | 否 | List<[CategoryTag](#ZH-CN_TOPIC_0000002772358074__zh-cn_topic_0000002022105729_zh-cn_topic_0000001896629956_p125584123502)> | 资产分类标签，最多返回20个资产标签。 |
| total | 是 | Integer | 玩家持有的总数。 |

**CategoryTag**

| **参数名称** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| name | 是 | String(16) | 分类显示名称。 |
| value | 是 | String(16) | 分类值（可用于查询资产明细）。 |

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
    "profile": {
        "title": "资产概览",
        "data": [
            {
                "label": "赛季胜利",
                "value": "168"
            }
        ]
    },
    "assets": [
        {
            "title": "皮肤收集",
            "layout": {
                "hasMore": false,
                "lineNum": 1,
                "columnNum": 3
            },
            "data": {
                "profile": {
                    "assetType": "skin",
                    "categories": [
                        {
                            "name": "SSS级",
                            "value": "SSS"
                        }
                    ],
                    "total": 968
                },
                "details": [
                    {
                        "name": "彩虹大聪明",
                        "idx": "string"
                    }
                ]
            }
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
