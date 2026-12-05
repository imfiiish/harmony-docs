---
title: "请求接口加签验证中，如果请求头“PayMercAuth”中bodySign字段为空值，会做验签吗？还是会先校验字段？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-faq-21
fileName: payment-faq-21
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Payment Kit（鸿蒙支付服务） > Payment Kit常见问题"
updated: "2026-11-30 07:08:55"
---
# 请求接口加签验证中，如果请求头“PayMercAuth”中bodySign字段为空值，会做验签吗？还是会先校验字段？

鉴权请求头“PayMercAuth”会先校验相关字段再做验签。bodySign字段设置为空值，Payment Kit服务器不会做验签，直接响应异常给商户。
