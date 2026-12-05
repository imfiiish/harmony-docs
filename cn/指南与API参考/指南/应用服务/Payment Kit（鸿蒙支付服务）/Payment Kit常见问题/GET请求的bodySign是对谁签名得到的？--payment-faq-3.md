---
title: "GET请求的bodySign是对谁签名得到的？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-faq-3
fileName: payment-faq-3
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Payment Kit（鸿蒙支付服务） > Payment Kit常见问题"
updated: "2026-11-30 07:08:14"
---
# GET请求的bodySign是对谁签名得到的？

GET请求需要对path url进行签名，例如[查询支付订单](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/payment-sys-query-order)的待签名内容是：“/api/v2/aggr/transactions/orders/{sysTransOrderNo}”。
