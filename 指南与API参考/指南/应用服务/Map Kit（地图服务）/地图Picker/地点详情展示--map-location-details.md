---
title: "地点详情展示"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-location-details
fileName: map-location-details
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Map Kit（地图服务） > 地图Picker"
updated: "2026-11-30 07:07:09"
---
# 地点详情展示

#### 场景介绍

本章节介绍如何集成地点详情展示控件。该控件提供便捷的地点详情展示功能以及导航和打车服务入口，开发者无需自行开发地图页面，即可实现用户点击“路线”按钮启动导航，或点击“打车”按钮发起打车。

**图1** 地点详情

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/VQ6KbJ84Q2KAm4IIvkNgBA/zh-cn_image_0000002826512801.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=67D32C4560135B3920DAB03A62D6434E6A7953C45ABDA99D3BC91BAAC7006DA5)

#### 约束与限制

使用该功能需满足以下条件：

- 地点详情展示功能支持Phone、Tablet、PC/2in1设备；从API版本26.0.1开始，新增支持Car设备。

#### 接口说明

地点详情控件功能主要由[sceneMap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap)命名空间下的[queryLocation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#querylocation)方法提供，更多接口及使用方法请参见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap)。

| 接口名 | 描述 |
| --- | --- |
| [LocationQueryOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#locationqueryoptions) | 查询地点详情的参数。 |
| [queryLocation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#querylocation)(context: common.[UIAbilityContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), options: [LocationQueryOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#locationqueryoptions)): Promise<void> | 查询地点详情。 |

#### 开发步骤

1. 导入相关模块。
  ```
  import { sceneMap } from '@kit.MapKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { common } from '@kit.AbilityKit';
  ```
2. 创建查询地点详情参数，调用[queryLocation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#querylocation)方法拉起地点详情页。
  ```
  // 方式一：传入siteId
  let queryLocationOptions: sceneMap.LocationQueryOptions = {
    siteId: "922207154068557824"
  };
  // 拉起地点详情页
  sceneMap.queryLocation(this.getUIContext().getHostContext() as common.UIAbilityContext, queryLocationOptions)
    .then(() => {
      console.info("QueryLocation", "Succeeded in querying location.");
    })
    .catch((err: BusinessError) => {
      console.error("QueryLocation", `Failed to query Location, code: ${err.code}, message: ${err.message}`);
    });
  
  // 方式二：传入location和name
  let queryLocationOptions: sceneMap.LocationQueryOptions = {
    location: {
      latitude: 39.9175,
      longitude: 116.3972
    },
    name: '故宫博物院'
  };
  // 拉起地点详情页
  sceneMap.queryLocation(this.getUIContext().getHostContext() as common.UIAbilityContext, queryLocationOptions)
    .then(() => {
      console.info("QueryLocation", "Succeeded in querying location.");
    })
    .catch((err: BusinessError) => {
      console.error("QueryLocation", `Failed to query Location, code: ${err.code}, message: ${err.message}`);
    });
  ```
