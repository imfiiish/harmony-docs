---
title: "查看应用信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569
fileName: agc-help-view-app-info-0000002282674569
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理应用"
updated: "2026-10-09 13:44:43"
---
# 查看应用信息

创建HarmonyOS应用/元服务后，您可以查看其相关信息，如Developer ID、项目ID、Client ID、APP ID等。

#### 查看开发者信息

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > APP ID”，点击“项目管理”页签，在“开发者”栏查看开发者信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/t2cbicGlQhWWeMOAqyonbw/zh-cn_image_0000002723230668.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=60FA6ACC087746858299AA3828B6D9778BDDBB62D5CE3A48290B48CE2A799116)
  | 参数 | 说明 |
  | --- | --- |
  | Developer ID | 开发者账号的唯一标识。 |
  | 验证公钥 | HarmonyOS 开发者中心服务器给您的服务器发送请求时，使用该公钥验证您的服务器签名。 |

#### 查看项目信息

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > APP ID”，点击“项目管理”页签，切换您需要查看的项目后，即可在“项目”栏查看对应项目的信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/ad_Nw4YyS923n6d1_GYCww/zh-cn_image_0000002723070744.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B7C8016B76E4CCEC18458F4E2BA4DEAF2F13F9FBBDC476350251FF5687AFBE3)
  | 参数 | 说明 |
  | --- | --- |
  | 项目ID | 项目的唯一标识。 |
  | 客户端ID-Client ID | 集成项目级SDK鉴权时的唯一标识。 |
  | 客户端ID-Client Secret | 集成项目级SDK鉴权时的密钥。 |
  | API密钥（凭据） | 一种访问华为服务的简单凭证，在您的服务端和华为服务端认证授权时使用。 |

#### 查看应用信息

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 左上角筛选需要查看的应用，即可在“基础信息 > 基本信息”页签查看对应的应用信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/RAETONn3T8-YiSyfEVC6nw/zh-cn_image_0000002723231716.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=950ADDB8F3F75B286CF08F68456BD3190D760CF77DE34936D0A75756DBA9D216)
  | 参数 | 说明 |
  | --- | --- |
  | APP ID | 应用的唯一标识。 |
  | 应用包名 | 软件包的唯一标识。 |
  | SHA256证书/公钥指纹 | 应用签名证书（.cer文件）的摘要信息，主要用于校验应用的真实性。 |
  | OAuth 2.0客户端ID(凭据)-Client ID | 集成应用级SDK鉴权时的唯一标识。 |
  | OAuth 2.0客户端ID(凭据)-Client Secret | 在创建应用后由HarmonyOS 开发者中心为应用分配密钥，用于OAuth鉴权。 |
