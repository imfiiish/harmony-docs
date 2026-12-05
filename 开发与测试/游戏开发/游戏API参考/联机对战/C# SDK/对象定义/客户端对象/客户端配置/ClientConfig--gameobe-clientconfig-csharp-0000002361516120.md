---
title: "ClientConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-clientconfig-csharp-0000002361516120
fileName: gameobe-clientconfig-csharp-0000002361516120
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 对象定义 > 客户端对象 > 客户端配置"
updated: "2026-10-26 08:59:41"
---
# ClientConfig

| Class Info |
| --- |
| namespace Com.Huawei.Game.Gobes public class ClientConfig 客户端初始化参数。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| ClientAppId | string | Mandatory | 客户端App ID。 说明： 您可登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，进入“开发者管理 > ID、证书和Profile> APP ID > APP ID列表” 获取“APP ID”信息。 |
| ClientId | string | Mandatory | 客户端ID。 说明： 您可登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理” 获取客户端ID中的“Client ID"信息。 |
| ClientSecret | string | Optional | 客户端密钥。 说明： 您可登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理” 获取客户端ID中的“Client Secret"信息。“ClientSecret”和“[AccessToken](#ZH-CN_TOPIC_0000002361516120__p1911592952919)”二者传其一即可，如果同时传入，将使用传入的AccessToken作为最终HarmonyOS 开发者中心接入凭证。 |
| ClientOpenId | string | Mandatory | 玩家ID。 说明： 可以是您的游戏在第三方平台生成的玩家ID，或者是您的自建账号体系生成的玩家ID。 |
| CreateSignature | Func<[Signature](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-signature-csharp-0000002395196065)> | Optional | 创建签名的算法，仅使用签名初始化SDK时必填。 |
| AccessToken | string | Optional | HarmonyOS 开发者中心接入凭证。 说明： “[ClientSecret](#ZH-CN_TOPIC_0000002361516120__p289813118119)”和“AccessToken”二者传其一即可，如果同时传入，将使用传入的AccessToken作为最终HarmonyOS 开发者中心接入凭证。 |
