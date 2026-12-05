---
title: "应用内通话消息在设备重启后的首次锁屏状态问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-faq-6
fileName: push-faq-6
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Push Kit（推送服务） > Push Kit常见问题"
updated: "2026-11-30 07:08:49"
---
# 应用内通话消息在设备重启后的首次锁屏状态问题

当终端处于设备重启后的首次锁屏状态时，应用子进程可能会因数据区加密而导致访问失败，进而出现业务无法正常执行的情况。请您在开发时适配此种场景，进行相关异常保护。
