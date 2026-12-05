---
title: "数据处理信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-agreement-dataprocessinginformation-0000002735809106
fileName: hdc-agreement-dataprocessinginformation-0000002735809106
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理账号 > 管理协议与声明 > 协议列表"
updated: "2026-11-02 02:20:11"
---
# 数据处理信息

本文档向使用了华为API或其他开发者服务的客户（简称“客户”）说明客户作为数据控制者，华为作为数据处理者时，华为如何存储和处理客户的用户数据。

#### 数据存储位置选择例外情况

客户个人数据存储于由客户选择的分发区域所决定的[数据中心](https://developer.huawei.com/consumer/cn/doc/20211)，但不适用于下列清单里的服务（“例外服务”）。对例外服务而言，数据中心位置取决于客户最终用户的活跃区域。下表阐释了如何在各项例外服务里确定客户最终用户的活跃区域。

|  |  |
| --- | --- |
| **HarmonyOS 开发者中心** **服务** | **客户最终用户的活跃区域** |
| 应用内支付 | 默认的客户最终用户活跃区域为用户在注册华为ID的时候选择的区域。如果用户在某一华为app上变更了其国家或地区，则该变更将被自动应用到用户的所有华为app。这意味着用户的最新选择将适用于其使用的所有华为app，且成为该用户的活跃区域。但是，即使用户变更了其国家或地区，已经收集和存储于变更前活跃区域数据中心的数据，将仍然停留在该数据中心，并不会被迁移到变更后的活跃区域所对应的数据中心。 **示例：**客户最终用户注册了一个华为ID，并在注册过程中选择了英国作为其区域，因此该用户的默认活跃区域为英国。如果该用户变更其在华为应用市场的区域至德国，则其使用的所有华为app的区域都会变更为德国，且其活跃区域也会变为德国。如果用户又在华为主题里将其区域变更为新加坡，则其使用的所有华为app的区域都会变更为新加坡，且其活跃区域也会变为新加坡。在变更至新加坡之前收集和存储的数据将会分别留存于英国和德国对应的数据中心，而变更至新加坡之后所收集和存储的数据则将会留存于新加坡对应的数据中心。 |
| 定位服务 | 该服务使用两条路由规则，规则使用优先级依次为：a. 用户SIM卡的MCC编码；b. 用户设备IP地址。 |
| 地图服务 | 客户最终用户的活跃区域由华为自己的全球路由规则来确定。华为通过四条路由规则来确定用户活跃区域。这四条规则使用的优先级依次为：（1）用户设备销售国；（2）用户SIM卡的MCC编码；（3）用户在设备操作系统选择的位置（locale.region）；（4）用户设备IP地址。 **注意：规则（3）仅适用于用户选择位置是中国的情况。** **示例：** 首先，我们尝试确认客户最终用户的设备销售国。如果我们能确认设备销售国，则该国即为用户的活跃区域。 如果我们不能确认设备销售国，我们将会确认用户设备是否含有SIM卡。如果我们检测到SIM卡，我们将尝试获取SIM卡的MCC国家，并使用该MCC国家作为用户的活跃区域。 如果尝试获取MCC国家失败，或用户设备并无SIM卡，我们将会确认用户操作系统设置的国家是否为中国。如是，我们将使用中国作为用户的活跃区域。 如果我们无法从用户设备操作系统中获得位置信息，或操作系统中的位置信息并非中国，则我们将尝试获得用户设备的IP地址，并使用IP地址对应的国家作为用户活跃区域。 |
| 位置服务 |  |
| 机器学习服务 |  |
| 图像服务 |  |
| 近距离通信 服务 | （1）在基于应用的消息场景中，客户最终用户的活跃区域由华为近距离通信服务的全球路由规则来确定。该服务使用两条路由规则，规则使用优先级依次为：a，用户SIM卡的MCC编码；b，用户设备IP地址。 **示例：** 首先，我们将会确认用户设备是否含有SIM卡。如果我们检测到SIM卡，我们将尝试获取SIM卡的MCC国家，并使用该MCC国家作为用户的活跃区域。 如果尝试获取MCC国家失败，或用户设备并无SIM卡，我们将尝试获得用户设备的IP地址，并使用IP地址对应的国家作为用户活跃区域。 （2）在基于信标的消息场景中，开发者在“开发者联盟”创建service account，对应的client ID将存储在中国、德国、新加坡、俄罗斯的Nearby服务器中，客户的其他个人数据的存储位置取决于客户选择的分发区域。 |
| 运动健康 服务 | 客户最终用户的活跃区域根据用户在注册华为ID时选择的区域来确定。 |
| 推送服务 | 客户最终用户的数据存储在客户选择的区域。当您发送消息给华为设备时，若最终用户的活跃区域与客户所选的区域不一致时，在消息发送的过程中，我们将跨境处理pushtoken、message、topic信息。客户最终用户的活跃区域由推送服务的全球路由规则来确定。该服务使用两条路由规则，规则使用优先级依次为：a，用户SIM卡的MCC编码；b，用户设备IP地址。 **示例：** 首先，我们将会确认用户设备是否含有SIM卡。如果我们检测到SIM卡，我们将尝试获取SIM卡的MCC国家，并使用该MCC国家作为用户的活跃区域。如果尝试获取MCC国家失败，或用户设备并无SIM卡，我们将尝试获得用户设备的IP地址，并使用IP地址对应的国家作为用户活跃区域。 |
| 分析服务 | Analytics服务端提供数据处理位置策略供开发者选用，开发者可以选择主动管理并指定数据处理位置或者由服务根据用户的活动区域匹配数据处理位置。 说明：由服务根据用户的活动区域匹配数据处理位置当前仅支持Android平台的应用。 当选用“由服务根据用户的活动区域匹配数据处理位置”时，客户最终用户的活跃区域由华为自己的全球路由规则来确定。华为通过四条路由规则来确定用户活跃区域。这四条规则使用的优先级依次为：（1）用户设备销售国；（2）用户SIM卡的MCC编码；（3）用户在设备操作系统选择的位置（locale.region）；（4）用户设备IP地址。 **注意：规则（3****）仅适用于用户选择位置是中国的情况。** **示例：** 首先，我们尝试确认客户最终用户的设备销售国。如果我们能确认设备销售国，则该国即为用户的活跃区域。 如果我们不能确认设备销售国，我们将会确认用户设备是否含有SIM卡。如果我们检测到SIM卡，我们将尝试获取SIM卡的MCC国家，并使用该MCC国家作为用户的活跃区域。 如果尝试获取MCC国家失败，或用户设备并无SIM卡，我们将会确认用户操作系统设置的国家是否为中国。如是，我们将使用中国作为用户的活跃区域。 如果我们无法从用户设备操作系统中获得位置信息，或操作系统中的位置信息并非中国，则我们将尝试获得用户设备的IP地址，并使用IP地址对应的国家作为用户活跃区域。 |

您可访问如下链接获悉相关数据中心信息：[https://developer.huawei.com/consumer/cn/doc/distribution/app/20211](https://developer.huawei.com/consumer/cn/doc/distribution/app/20211)。

#### 华为处理的个人数据清单

部分HarmonyOS 开发者中心服务在提供服务时会处理您用户的个人数据， 下表列出了客户作为数据控制者,华为作为数据处理者时，华为如何处理最终用户的个人数据。

|  |  |  |  |
| --- | --- | --- | --- |
| **HarmonyOS 开发者中心服务** | **个人数据** | **使用目的** | **存留期** |
| 认证服务 | Android平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-auth-android-sdksecurity-0000001053372658) IOS平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-auth-ios-sdksecurity-0000001053852688) Web平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-auth-web-sdksecurity-0000001053213968) 快应用平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-auth-quickapp-sdksecurity-0000001064188364) 快游戏平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-auth-quickgame-sdksecurity-0000001133708405) 微信小程序平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-auth-miniprogram-sdksecurity-0000001159441115) HarmonyOS-Java平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-auth-harmonyos-sdksecurity-0000001197369971) HarmonyOS-TypeScript平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-auth-harmonyts-sdksecurity-0000001471068238) |  |  |
| 云函数 | Android平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/android-sdk-security-0000002106156853) IOS平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/ios-sdk-security-0000001300496226) Web平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/web-sdk-security-0000001353496173) 快应用平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/quickapp-sdk-security-0000001353655905) 快游戏平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/quickgame-sdk-security-0000001300176442) 微信小程序平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/miniprogram-sdk-security-0000001353655909) HarmonyOS-Java平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/sdk-security-harmony-java-0000001300336382) HarmonyOS-TypeScript平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/harmony-ts-sdk-security-0000001522539289) |  |  |
| 云数据库 | Android平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-clouddb-sdk-data-security-notes-0000001080976892) IOS平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-clouddb-sdk-data-security-notes-ios-0000001080528846) Web平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-clouddb-sdk-data-security-notes-web-0000001127676481) 快应用平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-clouddb-sdk-data-security-notes-quickapp-0000001080976900) 快游戏平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-clouddb-sdk-data-security-notes-quickagame-0000001174735357) 微信小程序平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-clouddb-sdk-data-security-notes-miniprogram-0000001199593476) HarmonyOS-Java平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/sdk-data-security-notes-harmonyosjava-0000001590215473) 微信小游戏平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-clouddb-sdk-data-security-notes-minigame-0000001199273520) Server-Java平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-clouddb-sdk-data-security-notes-serverjava-0000001127794025) Server-Node平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-clouddb-sdk-data-security-notes-0000001898259233) |  |  |
| 云存储 | Android平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-cloudstorage-sdksecuity-android-0000001054847667) IOS平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-cloudstorage-sdksecuity-ios-0000001126781638) Web平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-cloudstorage-sdksecuity-web-0000001055726158) 快应用平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-cloudstorage-sdksecuity-quickapp-0000001072413980) HarmonyOS-Java平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-cloudstorage-sdksecuity-harmony-java-0000001491122788) HarmonyOS-TypeScript平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-cloudstorage-sdksecuity-harmonyos-ts-0000001522264721) Server-Java平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-cloudstorage-sdksecuity-java-0000001161976517) Server-Node平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-cloudstorage-sdksecuity-nodejs-0000001055088834) |  |  |
| 远程配置 | Android平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-remoteconfig-android-sdksecurity-0000001055867207) IOS平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-remoteconfig-ios-sdksecurity-0000001055277481) Web平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-remoteconfig-web-sdksecurity-0000001057269239) 快应用平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-remoteconfig-quickapp-sdksecurity-0000001064962132) 快游戏平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-remoteconfig-quickgame-sdksecurity-0000001087343494) 微信小程序平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-remoteconfig-miniprogram-sdksecurity-0000001148388816) HarmonyOS-Java平台：请参[见](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-remoteconfig-harmonyos-sdksecurity-0000001139007222)[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-remoteconfig-harmonyos-sdksecurity-0000001139007222) |  |  |
| App Linking | Android平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-applinking-sdksecurity-android-0000001055074739) IOS平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-applinking-sdksecurity-ios-0000001054263242) |  |  |
| 应用内消息 | Android平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-appmessage-sdksecurity-android-0000001072214798) IOS平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-appmessage-sdksecurity-ios-0000001272118585) HarmonyOS-Java平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-appmessage-sdksecurity-ios-0000001272118585) |  |  |
| 崩溃服务 | Android平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-crash-sdksecurity-0000001055580504) IOS平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-crash-sdksecurity-ios-0000001054980567) HarmonyOS-Java平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-crash-sdksecurity-harmonyos-0000001185279783) |  |  |
| 性能管理 | Android平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-apm-android-sdksecurity-0000001053087275) IOS平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-apm-ios-sdksecurity-0000001052968653) Web平台：请参见[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-apm-web-sdksecurity-0000001053100375) |  |  |
| 云缓存 | 应用缓存数据 | 云缓存提供数据缓存功能，使您的应用程序数据能够被缓存。您或您的应用程序可以添加或删除数据，云缓存不会以其他方式处理此类数据。 | 当您的应用程序在云缓存中创建数据时被保存。 当您的应用程序删除数据时会被立即删除。 您的应用程序也可以设定数据的失效期，失效期到达时数据会被立即删除。 |
| API网关 | 经由API GW传递的请求和响应中可能承载的用户数据。 | API GW仅按照您或您应用的指令来传递请求和响应消息，API GW本身并不解析和理解请求和响应的业务语义。 | 不保存，API网关仅透传或转发消息。 |
| A/B测试 | AAID | 使用AAID进行用户受众等条件的匹配，用以判断用户是否进入某个实验；当用户进入实验时，SDK会自动采集进入实验的事件上报到分析服务。 | 同分析服务。 |
| 应用基本信息 | 使用应用基本信息（应用ID、包名、版本号等）进行条件的匹配，用以判断用户是否进入某个实验。 | 不保存。与客户设置的过滤条件完成匹配处理后立即清除。 |  |
| 操作系统设置信息 | 使用操作系统设置信息（语言、版本、时间等）进行条件的匹配，用以判断用户是否进入某个实验。 |  |  |
| 用户属性 | 使用用户属性进行条件的匹配，用以判断用户是否进入某个实验。 |  |  |
| 设备信息 | 使用设备信息（设备芯片名称等）进行条件的匹配，用以判断用户是否进入某个实验。 |  |  |
| 开放式测试 | 手机号 | 通过发送邀请信息到该手机号码，邀请该用户参与beta测试。仅用于中国用户。 | 开发者在HarmonyOS 开发者中心平台删除用户帐号后所有相关的个人数据都会被清除。 |
| 邮箱地址 | 通过发送邀请信息到该邮箱地址，邀请该用户参与beta测试。用于全球用户。 |  |  |
| 用户名 | 开发者可以对所邀请的测试用户设置不同名称，用于区分标识不同测试用户。该用户名会显示在开发者界面上。 |  |  |
| DevEco低代码 | 商户ID | 开发者在华为支付申请的商户标识，用于标识商户主体信息。 | 开发者在DevEco低代码平台删除对应的支付连接器后所有相关的个人数据都会被清除。 |
| 密钥 | 开发者在华为支付平台设置的私钥，用于交易过程中交易信息的加密或解密。 |  |  |
| 应用内支付 | 请参见开发指南中的[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides/sdk-data-security-0000001050044906) |  |  |
| 推送服务 | 请参见开发指南中的[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides/sdk-data-security-0000001050042177) |  |  |
| 位置服务 | 请参见开发指南中的[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides/sdk-privacy-0000001248124670) |  |  |
| 地图服务 | 请参见开发指南中的[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides/sdk-android-data-security-0000002258022138) |  |  |
| 运动健康服务 | 请参见开发指南中的[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides/sdk-privacy-instructions-0000001659248818) |  |  |
| 机器学习服务 | 请参见开发指南中的[个人数据处理说明](https://developer.huawei.com/consumer/cn/doc/hiai-Guides/personal-data-0000001050038184) |  |  |
| 情景感知服务 | 请参见开发指南中的[个人数据处理说明](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides/personal-data-0000001050033115) |  |  |
| 近距离通信服务 | 请参见开发指南中的[SDK隐私声明](https://developer.huawei.com/consumer/cn/doc/system-Guides/sdk-data-security-0000001050040630) |  |  |
| 线上快速身份验证服务 | 请参见开发指南中的[个人数据处理说明](https://developer.huawei.com/consumer/cn/doc/Security-Guides/personal-data-0000001050990073) |  |  |
| 钥匙环服务 | 请参见开发指南中的[个人数据处理说明](https://developer.huawei.com/consumer/cn/doc/Security-Guides/personal-data-0000001417134361) |  |  |
| 钱包服务 | 请参见开发指南中的[个人数据处理说明](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides/personal-data-0000001050044347) |  |  |
| AR Engine | 请参见开发指南中的[个人数据处理说明](https://developer.huawei.com/consumer/cn/doc/graphics-Guides/personal-data-0000001050130916) |  |  |
| 图形引擎服务 | 请参见开发指南中的[个人数据处理说明](https://developer.huawei.com/consumer/cn/doc/graphics-Guides/personal-data-0000001052569929) |  |  |
| 搜索服务 | 请参见开发指南中的[个人数据处理说明](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides/personal-data-0000001055432252) |  |  |
| 定位服务 | 请参见开发指南中的[个人数据处理说明](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides/personal-data-0000001061554461) |  |  |
| 游戏性能调优 | 请参见开发指南中的[个人数据处理说明](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/smartperf-tool-personaldata-0000001665693901) |  |  |

#### 指导开发者如何帮助最终用户实现对数据的控制

#### 认证服务

**如何清除最终用户的数据**

1）客户在其应用中集成Auth SDK，调用SDK中deleteUser可实现对单个最终用户账号删除，删除账号后数据删除。

点击[这里](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agconnectauth-0000001054482530#section154883587214)查看接口使用的操作指导。

2）客户可在HarmonyOS 开发者中心门户上删除任意最终用户的账号。

3）客户可在 HarmonyOS 开发者中心门户上删除其创建HarmonyOS 开发者中心产品或客户可删除自己登录HarmonyOS 开发者中心进行应用开发管理的华为账号，该账号创建的所有项目及其关联的最终用户数据会全部删除。

**如何导出最终用户的数据**

1）客户在其应用中集成Auth SDK，调用SDK中的getCurrentUser可实现对单个最终用户账号的数据导出。

点击[这里](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agconnectauth-0000001054482530#section158064585233)查看接口使用的操作指导。

2）客户可集成Auth server SDK，调用AGCExportServe类中exportUserData方法来导出所有最终用户的数据。

点击[这里](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/auth-serversdk-agcauth-0000001055003341#section75324817913)查看接口使用的操作指导。

#### 开放式测试

**如何清除最终用户的数据**

客户可以执行单个或批量删除用户操作。

· 客户可以通过登录HarmonyOS 开发者中心平台打开“应用管理-分发-更多服务-用户列表”页面。在该页面会显示已添加的所有用户列表信息。点击列表对应的“编辑”按钮，进入编辑页面后可执行删除单个测试用户操作；

· 客户可以通过登录HarmonyOS 开发者中心平台打开“应用管理-分发-更多服务-用户列表”页面。在该页面会显示已添加的所有用户列表信息。点击列表对应的“删除”按钮，批量删除整个测试用户列表。

**如何导出最终用户的数据**

客户可以通过登录HarmonyOS 开发者中心平台打开“应用管理-分发-更多服务-用户列表”页面。在该页面会显示开发者已添加的所有用户列表信息。点击列表对应的“编辑”按钮，进入编辑页面后可以查看用户信息。

#### 性能管理

**指导开发者如何帮助最终用户实现对数据的控制**

华为性能管理服务将在最多5天内自动删除个人数据，并且仅存储无法用于识别用户的匿名数据。因此，华为无法为开发人员提供指导以帮助最终用户控制个人数据。

**如何打开/关闭华为服务器对开发者上报的最终用户个人数据的接收**

开发者可以通过[enableCollection](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/apms-0000001052488219)接口停止收集开发者应用的用户数据。

#### 预测服务

**如何清除最终用户的数据**

请参见Analytics Kit的[个人数据处理说明](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides-V5/android-personal-data-0000001050705120-V5#ZH-CN_TOPIC_0000001050705120__section21261115976)。

**如何导出最终用户的数据**

请参见Analytics Kit的[个人数据处理说明](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides-V5/android-personal-data-0000001050705120-V5#ZH-CN_TOPIC_0000001050705120__section21261115976)。

**如何打开/关闭华为服务器对开发者上报的最终用户个人数据的接收？**

请参见Analytics Kit的[个人数据处理说明](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides-V5/android-personal-data-0000001050705120-V5#ZH-CN_TOPIC_0000001050705120__section21261115976)。

如果开发者需要预测服务协助来满足开发者最终用户的数据主体权利，开发者可以通过[这里](https://developer.huawei.com/consumer/cn/support/feedback/#/)来申请协助。

#### 钥匙环服务

**如何清除最终用户的数据**

1）客户在其应用中集成Keyring SDK，调用SDK中CredentialClient#deleteCredential() API可以删除单个凭据。

点击[这里](https://developer.huawei.com/consumer/cn/doc/development/Security-References/credentialclient-0000001133185186#section1766202311152)查看接口使用的操作指导。
