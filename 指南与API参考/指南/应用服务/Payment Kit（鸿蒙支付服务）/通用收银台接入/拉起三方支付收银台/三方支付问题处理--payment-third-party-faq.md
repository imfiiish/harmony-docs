---
title: "三方支付问题处理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-third-party-faq
fileName: payment-third-party-faq
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Payment Kit（鸿蒙支付服务） > 通用收银台接入 > 拉起三方支付收银台"
updated: "2026-11-30 07:09:18"
---
# 三方支付问题处理

#### 接入微信H5 支付，支付完成后会停留在微信里面，没有自动返回应用，需要用户手动返回？

支付完成需回调页面可参见[这里](https://pay.weixin.qq.com/doc/v2/merchant/4011936869)。

目前deeplink拉起微信支付时，支付成功后可能停留在微信支付界面，无法自动返回应用。可通过[基于接口拉起方式](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-launch-third-party-payment-sdk)拉起三方支付收银台，支持微信支付成功后自动关闭并返回应用。
