---
title: "在室内时，在持续定位场景中设置interval为1，为何不生效"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-location-kit-3
fileName: faqs-location-kit-3
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 位置服务（Location Kit）"
updated: "2026-10-27 03:02:21"
---
# 在室内时，在持续定位场景中设置interval为1，为何不生效

在室内由于没有GNSS信号，返回的是网络位置。WLAN扫描功耗较大，系统限制每20秒扫描一次。因此，即使将interval设置为1，在室内也只能每20秒获取一次位置。
