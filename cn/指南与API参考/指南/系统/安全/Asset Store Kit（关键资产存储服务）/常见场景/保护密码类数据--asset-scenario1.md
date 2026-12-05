---
title: "保护密码类数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/asset-scenario1
fileName: asset-scenario1
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Asset Store Kit（关键资产存储服务） > 常见场景"
updated: "2026-11-30 07:14:19"
---
# 保护密码类数据

密码类数据可以是密码、登录令牌、信用卡号等用户敏感数据。

#### 场景描述

用户在应用/浏览器中登录账号时，可以选择“记住密码”（如图）。针对此种场景，应用/浏览器可以将用户密码存储在ASSET中，由ASSET保证用户密码的安全性。

用户再次打开登录界面时，应用/浏览器可以从ASSET中查询用户密码，并将其自动填充到密码输入框，用户只需点击“登录”按钮即可完成账号登录，极大地提升了用户体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/TlG7UOQWTp6ITfjL-uTAkQ/zh-cn_image_0000002826631933.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BBF9A32C938BEBD3EE5932B88139561D66AC33558B2388F7410D0D47C54A5BA)

#### 关键流程

业务调用ASSET保护密码类数据（后文统称为“关键资产”），可以参照以下流程进行开发。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/h1eGGyB4QPqNMbAKsS_CHA/zh-cn_image_0000002826511993.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=1047E23B92BD6ED302066AEB50679429C218BAD27143C005F177BAC1ECFFA5EC)

1. 业务查询符合条件的关键资产属性，根据查询成功/失败，判断关键资产是否存在。
  - 开发步骤参考查询关键资产(ArkTS) / 查询关键资产(C/C++)，代码示例参考查询单条关键资产属性(ArkTS) / 查询单条关键资产属性(C/C++)。
2. 如果关键资产不存在，业务可选择：
  - 新增关键资产，开发步骤参考新增关键资产(ArkTS) / 新增关键资产(C/C++)。
3. 如果关键资产存在，业务可选择：
  - 删除关键资产，开发步骤参考删除关键资产(ArkTS) / 删除关键资产(C/C++)。
  - 更新关键资产，开发步骤参考更新关键资产(ArkTS) / 更新关键资产(C/C++)。
  - 查询关键资产明文，开发步骤参考查询关键资产(ArkTS) / 查询关键资产(C/C++)，代码示例参考查询单条关键资产明文(ArkTS) / 查询单条关键资产明文(C/C++)。
