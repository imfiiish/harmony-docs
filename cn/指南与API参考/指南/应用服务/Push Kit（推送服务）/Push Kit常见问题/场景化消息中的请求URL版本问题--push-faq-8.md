---
title: "场景化消息中的请求URL版本问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-faq-8
fileName: push-faq-8
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Push Kit（推送服务） > Push Kit常见问题"
updated: "2026-11-30 07:08:52"
---
# 场景化消息中的请求URL版本问题

场景化消息[请求体结构](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-scenariozed-api-request-struct)中，请求URL版本为V3（https://push-api.cloud.huawei.com/v3/[projectId]/messages:send）时，仅支持给HarmonyOS Next/5.x及之后的系统版本推送通知；版本为V2（https://push-api.cloud.huawei.com/v2/[projectId]/messages:send）时，仅支持给HarmonyOS 3.x/4.x的系统版本推送通知。

**请使用V3版本**的请求URL（https://push-api.cloud.huawei.com/v3/[projectId]/messages:send）进行消息推送。
