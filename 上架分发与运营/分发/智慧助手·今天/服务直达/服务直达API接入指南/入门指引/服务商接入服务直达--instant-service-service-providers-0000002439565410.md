---
title: "服务商接入服务直达"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/instant-service-service-providers-0000002439565410
fileName: instant-service-service-providers-0000002439565410
lang: cn
section: "上架分发与运营 > 分发 > 智慧助手·今天 > 服务直达 > 服务直达API接入指南 > 入门指引"
updated: "2026-10-30 09:06:09"
---
# 服务商接入服务直达

如图为服务商代商家接入服务直达的流程。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/2pX91XrAR9uMyqTTIe0r5Q/zh-cn_image_0000002722961402.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0C68AFB08EEAADAD6B8169B313BE12A0DCFB43837413E5471CCF2D905BF4CE6)

为了实现对用户精准推荐，本地生活类的商品，需要先提交门店，再提交商品。电商类的商品，则无需传入门店信息，可直接提交商品。

**适用范围**

仅元服务。

**如何具备元服务的服务商资质**

需完成**[HarmonyOS开发服务商](https://developer.huawei.com/consumer/cn/partner/development-provider)**的入驻。具体请参见[服务商操作指南](https://developer.huawei.com/consumer/cn/doc/SPPartnerCenter-develop-Guides/sp_partner-hmos_develop_partner_guide-0000002101543573)。

**如何准备商家资质**

商家必须拥有开发者账号，否则无法创建商家应用。服务商根据产品要求，引导商家完成对应资质认证。

| 序号 | 操作步骤 | 说明 |
| --- | --- | --- |
| 1 | 账号注册 | 请参考[开发者账号注册](https://developer.huawei.com/consumer/cn/doc/start/registration-and-verification-0000001053628148)。 |
| 2 | 实名认证 | 请参考如下：[开发者企业账号实名认证](https://developer.huawei.com/consumer/cn/doc/start/ht-edrna-0000001154848578)。 |

商家资质的注册账号仅支持企业开发者，不支持个人开发者。

**如何搭建第三方平台**

搭建第三方平台步骤如下：

| 序号 | 操作步骤 | 说明 |
| --- | --- | --- |
| 1 | [准备材料](https://developer.huawei.com/consumer/cn/doc/SPPartnerCenter-develop-Guides/create-platform-0000002523075512) | 创建第三方平台前需准备可访问的平台网站、256*256像素且图片大小不超过500KB的平台图标以及用于接收华为平台推送消息与事件接收的URL。 |
| 2 | [创建第三方平台](https://developer.huawei.com/consumer/cn/doc/SPPartnerCenter-develop-Guides/create-platform-0000002523075512) | 填写第三方平台基本信息、设置权限集、完成开发配置。 |
| 3 | [配置第三方平台](https://developer.huawei.com/consumer/cn/doc/SPPartnerCenter-develop-Guides/obtain-development-infor-0000002523235520) | 编辑权限集、开发配置信息，或查看已设置的权限集及开发配置信息。 |
| 4 | [发布第三方平台](https://developer.huawei.com/consumer/cn/doc/SPPartnerCenter-develop-Guides/release-platform-0000002554235415) | 第三方平台创建并配置完成后，检查平台基本信息、开发配置信息准确无误后即可申请发布。审核通过后，第三方平台业务即可上线。 |

**如何完成商家授权**

商家授权流程如下：

| 序号 | 操作步骤 | 说明 |
| --- | --- | --- |
| 1 | [获取授权链接](https://developer.huawei.com/consumer/cn/doc/SPPartnerCenter-develop-Guides/obtain-authorization-link-0000002523075602) | 第三方平台审核通过后，即可与商家元服务建立授权关系，服务商可通过页面或接口获取授权链接。 **说明：** 如果商家采用**已有****元服务授权**模式授权，则需要商户先完成自行创建元服务对应的项目和应用。如果商家采用**新增元服务授权**模式授权，则服务商向商家获取授权的同时会自动创建元服务对应的项目和应用。 |
| 2 | [商家确认授权](https://developer.huawei.com/consumer/cn/doc/SPPartnerCenter-develop-Guides/confirm-authorization-0000002523235598) | 服务商获取授权链接后，将授权链接集成到服务商的网站中，商家通过授权链接完成授权。 |
| 3 | [（可选）商家管理授权](https://developer.huawei.com/consumer/cn/doc/SPPartnerCenter-develop-Guides/manage-authorization-0000002554235495) | 商家确认授权后，可进行更新授权和解除授权等操作。 |
| 4 | [查看已授权元服务信息](https://developer.huawei.com/consumer/cn/doc/SPPartnerCenter-develop-Guides/query-authorization-infor-0000002523075604) | 商家确认授权后，服务商可在第三方平台查看已授权元服务的信息。 |

**如何发布元服务**

请按照[HarmonyOS开发服务商开发指南](https://developer.huawei.com/consumer/cn/doc/SPPartnerCenter-develop-Guides/sp_partner-hmos_develop_develop_guide-0000002102828869)开发并上架元服务。

**如何通过API接入服务直达**

1. 配置鉴权方式。
2. 依次接入图片管理、门店管理及商品管理。
