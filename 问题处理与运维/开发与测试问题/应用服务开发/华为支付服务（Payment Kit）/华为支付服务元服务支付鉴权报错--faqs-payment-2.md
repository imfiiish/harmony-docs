---
title: "华为支付服务元服务支付鉴权报错"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-payment-2
fileName: faqs-payment-2
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 华为支付服务（Payment Kit）"
updated: "2026-10-27 03:02:20"
---
# 华为支付服务元服务支付鉴权报错

#### 问题现象

元服务接入华为支付服务，进行支付鉴权时出现报错，响应HTTP状态码:200，响应内容:{"resultCode":"200002","resultDesc":"签名错误","subCode":"INVALID_SIGNATURE","subDesc":"无效签名"}，如何解决？

#### 解决方案

该报错一般是由于开发者订单信息中的sign用的是预下单返回的sign，而orderStr.sign需要重新加签后才能使用。具体可参考[orderStr](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/payment-model#orderstr)和[签名规则](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/payment-rest-overview#签名规则)。
