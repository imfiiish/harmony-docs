---
title: "获取SDK配置信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-obtain-files-0000002236343310
fileName: agc-help-auth-obtain-files-0000002236343310
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务 > 开发准备"
updated: "2026-10-09 13:46:15"
---
# 获取SDK配置信息

#### 获取agconnect-services.json文件

为了简化您的配置步骤，HarmonyOS 开发者中心为您提供了应用配置信息，您只需要将配置信息添加到您的项目中。

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中选择目标应用。
3. 在左侧导航栏选择“基础信息”，点击“基本信息”页签，下载agconnect-services.json文件。
  - “不包含密钥”开关默认关闭，配置文件中将会包含HarmonyOS 开发者中心为应用分配的客户端密钥和API密钥信息，其中客户端密钥和API密钥均为密文。
  - 您也可以在下载JSON文件前打开“不包含密钥”开关，配置文件中将不包含密钥信息，客户端密钥和API密钥需要由您自行调用基础SDK的接口手动配置。
  - 如果您的套餐升级到了付费档，为避免被冒用产生异常账单，建议您打开“不包含密钥”开关，将密钥存储在您自己的服务器，并妥善保管。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/p8ZyZ03ZTCaOufyJkOWzvw/zh-cn_image_0000002753877607.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6F5F91B07F4E7D12917303D374ABE52EFD0B7ED0D3AF06D1195B4DF437E0A89)
