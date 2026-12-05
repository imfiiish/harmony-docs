---
title: "服务商接入鉴权方式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/instant-service-provider-authentication-0000002439308154
fileName: instant-service-provider-authentication-0000002439308154
lang: cn
section: "上架分发与运营 > 分发 > 智慧助手·今天 > 服务直达 > 服务直达API接入指南 > 入门指引 > 配置接口访问凭证"
updated: "2026-10-30 09:06:16"
---
# 服务商接入鉴权方式

服务商代理商家元服务接入服务直达前，需先**[与商家建立授权关系](https://developer.huawei.com/consumer/cn/doc/SPPartnerCenter-develop-Guides/obtain-authorization-0000002554235493)**。“授权权限集”中须包含 “应用开发与发布管理” 或 “服务集成与开发” 权限之一，方可代理该商家进行元服务的接入与配置。

服务商代理接入服务直达的鉴权方式为API 客户端鉴权。

#### 代调用流程

代调用华为开放服务的关键流程：

1. 服务商创建第三方平台时，在“权限集”列表页面，勾选代商家开发元服务的权限集“应用开发与发布管理” 或“服务集成与开发”。详情请参见创建第三方平台。
2. 商家在授权页面授权服务商“服务集成与开发”权限集。详情请参见商家确认授权。
3. 服务商获取平台级Token，获取生成的access_token字段。
4. 服务商调用服务直达相关API。

服务商应用服务器调用服务直达API时，需将服务商client_id和已获得的平台级认证Token（access_token字段）放在Authorization头部来进行鉴权。

**服务商client_id获取**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/KO29OQGgQk6O-HABLVGEAA/zh-cn_image_0000002752561179.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C3649C49B62410A9A178228879819146EE137599E4A5E7CF20F565A74385BD6)

**鉴权Header字段说明**

| 参数 | 是否必选 | 参数类型 | 描述 |
| --- | --- | --- | --- |
| Authorization | 是 | String | 通过[接口访问凭证](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/instant-service-access-credentials-0000002438476396)获取的鉴权令牌。 Bearer后面拼接空格，再拼接获取的鉴权信息（access_token）。 |
| client_id | 否 | String | 服务商接入场景必传。 API客户端ID。 创建第三方平台成功后系统自动分配的客户端ID，可在第三方管理平台“开发管理资料 > 开发配置 > 开发资料设置”页面中获取，详情请参见[接口访问凭证](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/instant-service-access-credentials-0000002438476396)。 |
| appId | 是 | String(64) | 在创建应用后，由华为开发者联盟为应用分配的唯一标识。参数取值详见[查看应用基本信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)中的应用-APP ID。 |

**请求示例**

```
GET https://connect-api.cloud.huawei.com/api/ability-platform-connect/hag-developer/v1/venues?venueId=1773242566167455872
Authorization: Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---****
Content-Type: application/json;charset=UTF-8
appId: 5981*****5845
client_id: 17355*****44*****67
```
