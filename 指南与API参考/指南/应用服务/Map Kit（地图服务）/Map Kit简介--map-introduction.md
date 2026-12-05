---
title: "Map Kit简介"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-introduction
fileName: map-introduction
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Map Kit（地图服务）"
updated: "2026-11-30 07:06:27"
---
# Map Kit简介

Map Kit（地图服务）为开发者提供强大而便捷的地图能力，助力全球开发者实现个性化显示地图、位置搜索和路径规划等功能，轻松完成地图构建工作。您可以轻松地在HarmonyOS应用/元服务中集成地图相关的功能，全方位提升用户体验。

Map Kit提供了全球3.2亿的 POI（Point of Interest，兴趣点）。在地图表达中，一个 POI可代表一家商铺、一栋办公楼、一处景点等等。

Map Kit不断优化丰富地图的细节呈现能力，例如在POI和路网信息展示方面，根据POI属性信息及区域路网差异，在不同层级比例尺条件下，为用户展示更合适的POI和路网信息。手势交互方面，提供了包括缩放、旋转、移动、倾斜等流畅的交互体验。

#### 场景介绍

中国大陆使用GCJ02坐标系，中国台湾和海外使用WGS84坐标系。详见[坐标纠偏](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-convert-coordinate)。

Map Kit提供以下功能，满足绝大多数地图开发的需求：

- [创建地图](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-presenting)：创建地图组件、设置地图属性、自定义地图等。
- [地图交互](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-controls-and-interaction)：控制地图的交互手势和交互按钮。
- [在地图上绘制](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-marker)：添加位置标记、覆盖物以及各种形状等。
- [位置搜索](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-site-search)：多种查询POI信息的能力，提供正地理编码、逆地理编码的能力。
- [路径规划](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-navi-routes)：提供驾车、步行、骑行路径规划能力。
- [静态图](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-static-diagram)：获取一张地图图片。
- [地图Picker](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-location-details)：提供地点详情展示控件、地点选取控件、区划选择控件。
- [通过地图应用实现导航等能力](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-petalmaps)：查看位置详情、查看路径规划、发起导航、发起内容搜索。
- [离线地图](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-offlinemapdata)：离线地图允许用户提前下载指定区域的地图数据，以便在无网络或网络不佳时正常使用地图功能。
- [地图计算工具](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-convert-coordinate)：华为地图涉及的2种坐标系及其使用区域和转换。

#### 约束和限制

#### 支持的国家/地区

请参见[支持的国家/地区](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-supported)。

#### 支持的设备

| 能力 | 支持的设备 |
| --- | --- |
| [创建地图](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-presenting) | 支持Phone、Tablet、PC/2in1、Wearable和Car。 **说明：** [室内图](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-presenting#室内图)功能支持Phone、Tablet、PC/2in1和Car。 |
| [地图交互](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-controls-and-interaction) | 支持Phone、Tablet、PC/2in1、Wearable和Car。 |
| [在地图上绘制](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-marker) | 支持Phone、Tablet、PC/2in1、Wearable和Car。 [矢量图层](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-mvt-overlay)功能支持Phone、Tablet和PC/2in1。 [流场图层](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-flow-field)功能支持Phone、Tablet和PC/2in1。 |
| [位置搜索](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-site-search) | 支持Phone、Tablet、PC/2in1、Wearable和Car。 |
| [路径规划](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-navi-routes) | 支持Phone、Tablet、PC/2in1、Wearable和Car。 |
| [静态图](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-static-diagram) | 支持Phone、Tablet、PC/2in1、Wearable和Car。 |
| [地图Picker](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-location-details) | 支持Phone、Tablet、PC/2in1和Car。 |
| [通过地图应用实现导航等能力](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-petalmaps) | 支持Phone、Tablet和PC/2in1。 **说明：** [打开地图应用的打车页面功能](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-petalmaps#打开地图应用打车页面)支持Phone和Tablet。 |
| [离线地图](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-offlinemapdata) | 支持Phone、Tablet和PC/2in1。 |
| [地图计算工具](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-convert-coordinate) | 支持Phone、Tablet、PC/2in1、Wearable和Car。 |

#### 示例代码

Map Kit（地图服务）示例代码，请参考[示例代码](https://gitcode.com/HarmonyOS_Samples/map-kit_-sample-code_-demo-arkts)。

#### 模拟器支持情况

- 通用差异：请参见“模拟器与真机的差异”。
- 模拟器：不支持显示我的位置、通过地图应用实现导航等能力、离线地图能力，以及不支持Wearable应用开发。
