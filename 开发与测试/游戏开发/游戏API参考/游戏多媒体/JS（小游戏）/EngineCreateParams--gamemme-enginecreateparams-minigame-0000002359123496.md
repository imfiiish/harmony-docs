---
title: "EngineCreateParams"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-minigame-0000002359123496
fileName: gamemme-enginecreateparams-minigame-0000002359123496
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > JS（小游戏）"
updated: "2026-10-26 08:59:35"
---
# EngineCreateParams

| Interface Info |
| --- |
| export interface EngineCreateParams 多媒体对象创建参数。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| openId | string | Mandatory | 玩家ID。 说明： 可以是您的游戏在第三方平台生成的玩家ID，或者是您的自建账号体系生成的玩家ID。 |
| clientId | string | Mandatory | 客户端ID。 说明： 您可登录HarmonyOS 开发者中心，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理”获取客户端ID中的“Client ID”信息。 |
| clientSecret | string | Optional | 客户端密钥。 说明： 您可登录HarmonyOS 开发者中心，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理”获取客户端ID中的“Client Secret”信息。“clientSecret”和“[cpAccessToken](#ZH-CN_TOPIC_0000002359123496__p1531183711516)”二者传其一即可，如果同时传入，将使用传入的“cpAccessToken”作为最终HarmonyOS 开发者中心接入凭证。 |
| appId | string | Mandatory | 应用ID。 说明： 您可登录HarmonyOS 开发者中心，进入“开发者管理 > ID、证书和Profile> APP ID > APP ID列表”获取“APP ID”信息。 |
| cpAccessToken | string | Optional | HarmonyOS 开发者中心接入凭证。 说明： “[clientSecret](#ZH-CN_TOPIC_0000002359123496__p184892917140)”和“cpAccessToken”二者传其一即可，如果同时传入，将使用传入的“cpAccessToken”作为最终HarmonyOS 开发者中心接入凭证。 |
| apiKey | string | Optional | API密钥，仅实现语音消息转文本功能时需要。 说明： 您可登录HarmonyOS 开发者中心，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理”获取“API密钥（凭据）”信息。 |
| sign | string | Optional | 安全签名。 说明： 仅使用签名初始化SDK时，此参数为必传参数。 |
| nonce | string | Optional | 随机字符串。 说明： 仅使用签名初始化SDK时，此参数为必传参数。 |
| timestamp | string | Optional | 时间戳。 说明： 仅使用签名初始化SDK时，此参数为必传参数。 |
| isEnableAudioMsg | boolean | Optional | 是否启用语音消息特性。 true：启用。false：不启用。 默认为true。 |
| isEnableRtm | boolean | Optional | 是否启用RTM特性。 true：启用。false：不启用。 默认为true。 |
