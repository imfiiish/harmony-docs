---
title: "获取收货地址"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-choose-address
fileName: account-guide-atomic-choose-address
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > 经营履约能力开发 > 账号 > 获取华为账号用户信息"
updated: "2026-11-27 07:15:18"
---
# 获取收货地址

#### 场景介绍

当元服务需要获取用户收货地址时，可使用[选择收货地址Button](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scenario-fusion-button-ship-to)，引导用户添加或选择已有的收货地址，并最终获取用户的收货地址。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/cR1POGGTRZ-Edn2rVNSEig/zh-cn_image_0000002825338345.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D93BAE0231ECD59E349C3116DA90027BD32C3C7BE74AFC4D28539B4F604AB3E)

#### 约束与限制

收货地址中的手机号信息仅支持输入中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）手机号、地址信息只支持填写中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/5YYOi_pdQdaOZzz7ZB03ZQ/zh-cn_image_0000002797058350.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F95F1C67E7C4952D7E9D879A74DAEBC8FB5685DEFD04EA72B1C6EFD86976189)

流程说明：

1. 用户需要使用收货地址时，元服务通过调用Scenario Fusion Kit对应的Button组件并设置openType为CHOOSE_ADDRESS，打开华为账号收货地址管理页面。
2. 用户可以在收货地址管理页面添加新的收货地址或者选择已有收货地址，点击确认后可将选择的收货地址返回给元服务。

#### 开发前提

在进行代码开发前，请先确认以下准备工作是否完成：

1、是否完成[申请账号权限](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-permissions)，未申请通过调用获取收货地址API，将返回[1008100005 应用未申请对应permissions权限](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-account-kit#section1008100005-应用未申请对应permissions权限)错误码，无法获取收货地址。

如果在权限申请前已完成“配置签名和指纹”，则需要重新[申请调试Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-profile-0000002248181278)，并重新[手动配置签名信息](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)。

2、是否完成[配置签名和指纹](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-atomic-sign-fingerprints)、[配置Client ID](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-atomic-client-id)，未配置调用获取收货地址API，将返回[1008100004 应用指纹证书校验失败](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-account-kit#section1008100004-应用指纹证书校验失败)错误码，无法获取收货地址。

#### 开发步骤

开发者可参考Scenario Fusion Kit的[选择收货地址Button](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scenario-fusion-button-ship-to)开发指南完成代码开发。
