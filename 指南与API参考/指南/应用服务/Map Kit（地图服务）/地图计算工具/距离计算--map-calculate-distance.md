---
title: "距离计算"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-calculate-distance
fileName: map-calculate-distance
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Map Kit（地图服务） > 地图计算工具"
updated: "2026-11-30 07:07:38"
---
# 距离计算

#### 场景介绍

根据用户指定的两个经纬度坐标点，计算这两个点间的直线距离，单位为米。

#### 接口说明

以下是距离计算功能相关接口，主要由[map](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-module-desc)命名空间下的[calculateDistance](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-functions#calculatedistance)方法提供，更多接口及使用方法请参见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-functions#calculatedistance)。

| 接口名 | 描述 |
| --- | --- |
| [mapCommon.LatLng](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#latlng) | 经纬度对象。 |
| [calculateDistance](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-functions#calculatedistance)(from: [mapCommon.LatLng](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#latlng), to: [mapCommon.LatLng](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#latlng)): number | 计算坐标点之间的距离。 |

#### 开发步骤

1. 导入相关模块。
  ```
  import { map, mapCommon } from '@kit.MapKit';
  ```
2. 初始化需要计算的坐标，调用[calculateDistance](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-functions#calculatedistance)方法计算距离。
  ```
  let fromLatLng: mapCommon.LatLng = {
    latitude: 38.123456,
    longitude: 118.123456
  };
  let toLatLng: mapCommon.LatLng = {
    latitude: 39.147258,
    longitude: 119.159357
  };
  // 计算坐标点之间的距离
  let distance = map.calculateDistance(fromLatLng, toLatLng);
  ```
