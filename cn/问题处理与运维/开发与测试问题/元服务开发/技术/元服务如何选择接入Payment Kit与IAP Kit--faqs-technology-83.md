---
title: "元服务如何选择接入Payment Kit与IAP Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-83
fileName: faqs-technology-83
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 技术"
updated: "2026-10-27 03:14:28"
---
# 元服务如何选择接入Payment Kit与IAP Kit

#### 问题现象

元服务开发过程中如何选择接入IAP Kit或Payment Kit？

#### 背景知识

HarmonyOS生态主要提供两种支付服务解决方案：

- Payment Kit为实体商品或服务提供支付能力，适用于酒店服务、出行服务、充值缴费等需要线下履约的业务。
- IAP Kit专注于数字商品（虚拟商品）的支付服务，适用于游戏道具、会员订阅等虚拟商品交易。

#### 解决方案

[Payment Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-introduction)和[IAP Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/iap-introduction)是HarmonyOS中两种独立的支付服务，适用于不同场景，核心区别如下：

1. 功能定位差异：
  | 特性 | Payment Kit | IAP Kit |
  | --- | --- | --- |
  | 商品类型 | 实体商品或服务（如酒店服务、出行服务、充值缴费服务等） | 数字商品（虚拟商品，如游戏道具、会员订阅等） |
  | 支付场景 | 线上线下综合交易 | 应用内虚拟交易 |
  | 特色能力 | 订阅管理、自动续费 | 用户身份验证（实名/人脸核身）、数字人民币 |
2. 支付流程对比：
  - Payment Kit支持多种支付场景，如商品基础支付、平台类商户合单支付、数字人民币支付。通过混合支付、纯外部支付支持对接第三方支付渠道。
  - IAP Kit通过系统级支付API快速启动IAP收银台，实现应用内支付，详细可查看商品购买。不支持对接第三方支付。

元服务支付接入选择应基于商品类型和业务场景进行决策：

- 数字商品（虚拟商品）：优先选用IAP Kit。
- 实体商品/服务：选择Payment Kit。
