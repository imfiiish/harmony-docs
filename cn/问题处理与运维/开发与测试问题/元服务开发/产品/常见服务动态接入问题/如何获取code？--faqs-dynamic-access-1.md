---
title: "如何获取code？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-dynamic-access-1
fileName: faqs-dynamic-access-1
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 产品 > 常见服务动态接入问题"
updated: "2026-10-27 03:14:29"
---
# 如何获取code？

目前服务动态支持 2 种方式获取code：

1. 使用华为支付订单号sysTransOrderNo作为code（用户需在前端拉起过华为支付收银台，通过华为支付下单后获取）。对于合单支付场景，需使用子订单号作为code，多个子订单可用于激活多个卡片进行消息发送；
2. 通过前端场景化button获取code，参考服务动态授权码Button。
