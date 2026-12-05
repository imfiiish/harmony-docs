---
title: "获取发票抬头"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-select-invoice-title
fileName: account-guide-atomic-select-invoice-title
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > 经营履约能力开发 > 账号 > 获取华为账号用户信息"
updated: "2026-11-27 07:15:20"
---
# 获取发票抬头

#### 场景介绍

当元服务需要获取用户发票抬头时，可使用[选择发票抬头Button](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scenario-fusion-button-invoice-title)，帮助用户打开发票抬头选择页面进行选择或管理发票抬头。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/bYMN3kVWQM-skbbybPXyBw/zh-cn_image_0000002796898410.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=0391B024C9580A19F420D9C9AA45125A89E7623439357330C00114DC8432B197)

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/9aXKLl9IRfyeKKPm-UNCAQ/zh-cn_image_0000002825418369.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=61140D6B7B29BEBC93EBD0E05FF5B63542BAABFF212D8E290B2ADB8B8F85BBC6)

流程说明：

1. 用户需要使用发票抬头时，元服务通过调用Scenario Fusion Kit对应的Button组件并设置openType为CHOOSE_INVOICE_TITLE，打开华为账号发票抬头选择页。
2. 用户可以在发票抬头选择页选择已有发票抬头或者跳转到发票抬头管理页进行增加，用户点击确认后将关闭发票抬头选择页面，并返回用户选择的发票抬头。

#### 开发前提

在进行代码开发前，请确保已按照“开发准备”章节中的指导完成[配置签名和指纹](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-atomic-sign-fingerprints)、[配置Client ID](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-atomic-client-id)。该场景无需申请账号权限。

#### 开发步骤

开发者可参考Scenario Fusion Kit的[选择发票抬头Button](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scenario-fusion-button-invoice-title)开发指南完成代码开发。
