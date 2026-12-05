---
title: "地点选取"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-location-selecting
fileName: map-location-selecting
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Map Kit（地图服务） > 地图Picker"
updated: "2026-11-30 07:07:38"
---
# 地点选取

#### 场景介绍

本章节将向您介绍如何集成地点选取控件，您无需自己开发地图页面，可快速实现地点选取的能力。该控件不支持在智能表设备中调用。

**图1** 地点选取页

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/Auw8TlbfRvioBqvPno_Www/zh-cn_image_0000002798152806.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=E01982932E5047786C09284ED95A2219C5FCD3C46DFD8F7EA2B4CF2C067D5C16)

**图2** 地点选取

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/yUj241a8S0aBWema1q3wmg/zh-cn_image_0000002797992878.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=69779C61DA3AF62B9E431F7FDCAEBF99CE39DD2437534CFFA3938DCEB5F0E5F5)

#### 约束与限制

使用该功能需满足以下条件：

- 地点选取功能仅支持Phone、Tablet、PC/2in1设备；从API版本26.0.1开始，新增支持Car设备。

#### 接口说明

地点选取控件功能主要由[sceneMap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap)命名空间下的[chooseLocation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#chooselocation)方法提供，更多接口及使用方法请参见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap)。

| 接口名 | 描述 |
| --- | --- |
| [LocationChoosingOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#locationchoosingoptions) | 地点选取的参数。 |
| [chooseLocation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#chooselocation)(context: common.[UIAbilityContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), options: [LocationChoosingOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#locationchoosingoptions)): Promise<[LocationChoosingResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#locationchoosingresult)> | 地点选取。 |
| [LocationChoosingResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#locationchoosingresult) | 地点选取的返回结果。 |

#### 开发步骤

1. 导入相关模块。
  ```
  import { sceneMap } from '@kit.MapKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { common } from '@kit.AbilityKit';
  ```
2. 创建地点选取参数，调用[chooseLocation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#chooselocation)方法拉起地点选取页。
  ```
  let locationChoosingOptions: sceneMap.LocationChoosingOptions = {
    // 地图中心点坐标
    location: {
      latitude: 39.91804051376904,
      longitude: 116.3970536796932
    },
    // 展示搜索控件
    searchEnabled: true,
    // 展示附近POI
    showNearbyPoi: true
  };
  // 拉起地点选取页
  sceneMap.chooseLocation(this.getUIContext().getHostContext() as common.UIAbilityContext,
    locationChoosingOptions).then((data) => {
    console.info('ChooseLocation', 'Succeeded in choosing location.');
  }).catch((err: BusinessError) => {
    console.error('ChooseLocation', `Failed to choose location, code: ${err.code}, message: ${err.message}`);
  });
  ```
