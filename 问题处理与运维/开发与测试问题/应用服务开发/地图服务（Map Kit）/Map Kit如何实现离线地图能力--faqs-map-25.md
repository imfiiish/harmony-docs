---
title: "Map Kit如何实现离线地图能力"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-map-25
fileName: faqs-map-25
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 地图服务（Map Kit）"
updated: "2026-10-27 03:02:28"
---
# Map Kit如何实现离线地图能力

#### 问题现象

应用在使用地图时，可能存在特殊环境无网络情况，Map Kit如何实现离线地图能力。

#### 解决方案

HarmonyOS Next从API 20版本开始支持离线地图能力。

1. 手机打开“地图”应用（Petal Maps）,选择“我的”-“离线地图”-“地图资源管理”-“地区列表”，下载“全球基础包”，如果需要更详细的城市地图，可在“地区列表”页面下载指定城市的离线地图。
2. 开发应用时，按照地图显示章节创建地图。应用运行后，在无网络情况下，自动使用步骤1下载的离线地图。
