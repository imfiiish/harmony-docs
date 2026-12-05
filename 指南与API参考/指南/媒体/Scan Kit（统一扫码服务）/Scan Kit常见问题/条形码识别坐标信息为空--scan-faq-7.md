---
title: "条形码识别坐标信息为空"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scan-faq-7
fileName: scan-faq-7
lang: cn
section: "指南与API参考 > 指南 > 媒体 > Scan Kit（统一扫码服务） > Scan Kit常见问题"
updated: "2026-11-30 07:06:02"
---
# 条形码识别坐标信息为空

**问题现象**

条形码识别场景下，存在识别成功后，返回位置信息为空的现象。

**解决措施**

由于条形码识别逻辑中，算法返回的位置信息可能位于同一行或同一列，无法返回外接矩形。在此场景下，开发者需判断位置信息是否为空，并进行相应处理。
