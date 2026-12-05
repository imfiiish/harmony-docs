---
title: "EngineCreateParams"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-harmonyos-0000002392643493
fileName: gamemme-enginecreateparams-harmonyos-0000002392643493
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上 > Model"
updated: "2026-10-26 08:59:36"
---
# EngineCreateParams

| Interface Info |
| --- |
| export interface EngineCreateParams 创建游戏多媒体实例参数。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| context | Context | Mandatory | UiAbilityContext，获取方式请参见[应用上下文Context](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/application-context-stage)。 |
| countryCode | string | Optional | 国家码，用于网关路由，默认CN。 |
| openId | string | Mandatory | 玩家ID。 说明： 可以是您的游戏在第三方平台生成的玩家ID，或者是您的自建账号体系生成的玩家ID。 |
| clientId | string | Mandatory | 客户端ID。 说明： 您可登录HarmonyOS 开发者中心，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理”获取客户端ID中的“Client ID”信息。 |
| clientSecret | string | Optional | 客户端密钥。 说明： 您可登录HarmonyOS 开发者中心，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理”获取客户端ID中的“Client Secret”信息。 “clientSecret”和“[cpAccessToken](#ZH-CN_TOPIC_0000002392643493__p1531183711516)”二者传其一即可，如果同时传入，将使用传入的“cpAccessToken”作为最终HarmonyOS 开发者中心接入凭证。 |
| appId | string | Mandatory | 应用ID。 说明： 您可登录HarmonyOS 开发者中心，进入“开发者管理 > ID、证书和Profile> APP ID > APP ID列表”获取“APP ID”信息。 |
| cpAccessToken | string | Optional | HarmonyOS 开发者中心接入凭证。 说明： “[clientSecret](#ZH-CN_TOPIC_0000002392643493__p184892917140)”和“cpAccessToken”二者传其一即可，如果同时传入，将使用传入的“cpAccessToken”作为最终HarmonyOS 开发者中心接入凭证。 |
| apiKey | string | Optional | API密钥，仅实现语音转文本功能时需要。 说明： 您可登录HarmonyOS 开发者中心，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理”获取“API密钥（凭据）”信息。 |
| sign | string | Optional | 安全签名。 说明： 仅[使用签名初始化SDK](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-initializing-signatures-harmonyos-0000002338768945)时，此参数为必传参数。 |
| nonce | string | Optional | 随机字符串。 说明： 仅[使用签名初始化SDK](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-initializing-signatures-harmonyos-0000002338768945)时，此参数为必传参数。 |
| timestamp | string | Optional | 时间戳。 说明： 仅[使用签名初始化SDK](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-initializing-signatures-harmonyos-0000002338768945)时，此参数为必传参数。 |
| logEnable | boolean | Optional | 是否开启SDK日志记录。 true：启用。 false：不启用。 默认为true。 |
| logLevel | [LogLevel](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-loglevel-harmonyos-0000002359123384) | Optional | 日志级别，默认为INFO。 |
| logPath | string | Optional | 日志路径，必须为沙箱路径，沙箱路径可以通过Context获取，可参考[Stage模型](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-context)。默认值为filesDir。 |
| logSize | number | Optional | 日志存储大小,单位：字节，默认值为10485760。 |
| logFileCount | number | Optional | 日志文件数量，单位：个，默认值为10。 |
