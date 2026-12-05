---
title: "为什么fromScreenLocation接口和getVisibleRegion接口获取的矩形顶点坐标不一致"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-map-22
fileName: faqs-map-22
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 地图服务（Map Kit）"
updated: "2026-10-27 03:02:28"
---
# 为什么fromScreenLocation接口和getVisibleRegion接口获取的矩形顶点坐标不一致

#### 问题现象

通过fromScreenLocation接口获取的屏幕中地图边界坐标经纬度和getVisibleRegion接口获取的可视区域的坐标经纬度不一致。

#### 解决方案

[fromScreenLocation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-projection#fromscreenlocation)接口获取的是屏幕中展示的完整地图的矩形四个角所在位置坐标。

[getVisibleRegion](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-projection#getvisibleregion)接口获取的是地图相机的矩形可视区域坐标，可视区域不包括padding边界。

所以当相机设置了padding边界时，fromScreenLocation接口和getVisibleRegion接口获取矩形区域四个顶点坐标会不一致。
