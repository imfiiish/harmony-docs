---
title: "EngineCreateParams"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-csharp-native-0000002392723529
fileName: gamemme-enginecreateparams-csharp-native-0000002392723529
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（Native） > Model"
updated: "2026-10-26 08:59:40"
---
# EngineCreateParams

| Class Info |
| --- |
| public class EngineCreateParams 创建游戏多媒体实例参数。 |

#### Properties

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| OpenId | string | Mandatory | 玩家ID。 说明： 可以是您的游戏在第三方平台生成的玩家ID，或者是您的自建账号体系生成的玩家ID。 |
| ClientId | string | Mandatory | 客户端ID。 说明： 您可登录HarmonyOS 开发者中心，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理”获取客户端ID中的“Client ID”信息。 |
| ClientSecret | string | Optional | 客户端密钥。 说明： 您可登录HarmonyOS 开发者中心，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理”获取客户端ID中的“Client Secret”信息。“ClientSecret”和“[CpAccessToken](#ZH-CN_TOPIC_0000002392723529__p168811634910)”二者传其一即可，如果同时传入，将使用传入的“CpAccessToken”作为最终HarmonyOS 开发者中心接入凭证。 |
| AppId | string | Mandatory | 应用ID。 说明： 您可登录HarmonyOS 开发者中心，进入“开发者管理 > ID、证书和Profile> APP ID > APP ID列表”获取客户端ID中的“APP ID”信息。 |
| ApiKey | string | Mandatory | API密钥，仅实现语音转文本功能时需要。 说明： 您可登录HarmonyOS 开发者中心，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理”获取客户端ID中的“API密钥（凭据）”信息。 |
| LogEnable | bool | Optional | 是否开启SDK日志记录。 true：开启false：不开启 |
| LogPath | string | Optional | 日志路径。 |
| LogSize | int | Optional | 日志存储大小，单位：字节。 |
| CountryCode | string | Optional | 国家码，默认CN。 |
| CpAccessToken | string | Optional | HarmonyOS 开发者中心接入凭证。 说明： “[ClientSecret](#ZH-CN_TOPIC_0000002392723529__p13481395247)”和“CpAccessToken”二者传其一即可，如果同时传入，将使用传入的“CpAccessToken”作为最终HarmonyOS 开发者中心接入凭证。 |
| Sign | string | Optional | 开发者生成的接入签名。 说明： 仅使用签名初始化SDK时需要使用该属性。 |
| Nonce | string | Optional | 开发者接入签名的随机数。 说明： 仅使用签名初始化SDK时需要使用该属性。 |
| Timestamp | string | Optional | 开发者接入签名的时间戳。 说明： 仅使用签名初始化SDK时需要使用该属性。 |
