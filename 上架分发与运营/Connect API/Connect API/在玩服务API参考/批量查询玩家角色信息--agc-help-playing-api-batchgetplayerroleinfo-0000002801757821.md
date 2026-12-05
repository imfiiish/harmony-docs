---
title: "批量查询玩家角色信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-playing-api-batchgetplayerroleinfo-0000002801757821
fileName: agc-help-playing-api-batchgetplayerroleinfo-0000002801757821
lang: cn
section: "上架分发与运营 > Connect API > Connect API > 在玩服务API参考"
updated: "2026-11-06 06:08:02"
---
# 批量查询玩家角色信息

#### 功能介绍

华为游戏服务器调用此接口批量查询玩家角色信息。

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

#### Header参数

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
| lang | 是 | String(20) | 语言，用于获取不同语言的[玩家角色信息](#ZH-CN_TOPIC_0000002801757821__zh-cn_topic_0000002075016173_zh-cn_topic_0000001850302325_p031535817384)，至少需要支持zh_CN（中文）和en_US（英文）。 |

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
    "lang": "zh_CN"
}
```

#### 响应参数

| 参数 | 是否必选 | 类型 | 说明 |
| --- | --- | --- | --- |
| result | 是 | Integer | 操作结果： 0：表示成功1：验签失败2：超时3：业务信息错误31：游戏号不存在94：系统错误95：IO错误96：错误的url97：错误的响应98：参数错误99：其他错误 |
| roles | 否 | List<[PlayerRoleInfo](#ZH-CN_TOPIC_0000002801757821__zh-cn_topic_0000002075016173_zh-cn_topic_0000001850302325_p26732703020)> | 玩家角色信息，最多返回20个角色信息，按照最近登录时间倒序排序。语言版本应与请求参数中的[lang](#ZH-CN_TOPIC_0000002801757821__zh-cn_topic_0000002075016173_zh-cn_topic_0000001850302325_p43721152163812)参数指定的一致。 |

**PlayerRoleInfo**

| 参数名称 | 是否必选 | 参数类型 | 描述 |
| --- | --- | --- | --- |
| roleId | 是 | String(32) | 角色ID。 |
| roleName | 是 | String(64) | 角色昵称。 |
| serverId | 否 | String(32) | 区服ID。若涉及多个区服可不传。 |
| serverName | 否 | String(64) | 区服名称。若涉及多个区服可不传。 |
| avatar | 是 | [PlayerAvatar](#ZH-CN_TOPIC_0000002801757821__zh-cn_topic_0000002075016173_p613810596546) | 头像信息。 |

**PlayerAvatar**

| **参数名称** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| imgUrl | 是 | String(256) | 头像图片的URL。头像图片支持jpg、jpeg、bmp、png格式，URL需要携带**图片的后缀**，并且图片地址需要https格式，例如https://test.abc.com/testPath/test.**png**。 |
| updateTime | 否 | Long | 头像更新时间戳，即距离GMT时间1970年1月1号0时0分0秒所差的毫秒数。 |
| imgHash | 否 | String(64) | 头像SHA256值。 注意： updateTime与imgHash二选一，不可都为空。 |

#### 响应示例

```
{
    "result": 0,
    "roles": [
        {
            "roleId": "4563971",
            "roleName": "测试1号",
            "serverId": "1232654",
            "serverName": "官服一区",
            "avatar": {
                "imgUrl": "https://test.jpg",
                "updateTime": 1729584156,
                "imgHash": "d5f9fd84e81*****7aef63b093a75"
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
