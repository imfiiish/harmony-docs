---
title: "接入规范学习"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-access-specifications
fileName: payment-access-specifications
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Payment Kit（鸿蒙支付服务）"
updated: "2026-11-30 07:06:39"
---
# 接入规范学习

为了确保用户获得良好的支付体验，Payment Kit制定了相关接入规范，请开发者遵照执行，具体要求（非强制性）如下：

#### 支付方式呈现

1. 涉及支付公司名称，请统一使用：**花瓣支付（深圳）有限公司**。
2. 涉及支付方式说明（如涉及根据系统语言环境做国际化，也请对该支付方式说明一并做处理），请统一使用：**华为支付（中文）**、**Huawei Pay（英文）**。
3. 华为支付提供了支付图标设计规范，以此保证用户在使用华为支付时拥有一致的支付视觉体验，有关设计规范请参阅[华为支付设计规范](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/huaweipay-0000002054558905)。
4. 华为支付logo资源可[在此下载](https://developer.huawei.com/consumer/cn/design/resource/)。

#### 支付体验要求

1. 建议在应用的订单页或支付页内直接拉起华为支付收银台，不建议跳转空白页拉起收银台。
2. 商户收银台展示数字人民币支付入口时，需与其他支付App在同一层级，建议不要隐藏数字人民币支付入口或满足一定条件后才在收银台页面展示。具体参考如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/mqLRQvsZT-mDK1rfbtJeWQ/zh-cn_image_0000002797992906.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A8A10C8611E08975765024803BB07EDB4C36C55FF1EE018912A438E45F12AE7)
