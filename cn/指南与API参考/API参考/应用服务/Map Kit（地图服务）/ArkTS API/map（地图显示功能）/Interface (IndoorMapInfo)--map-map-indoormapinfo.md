---
title: "Interface (IndoorMapInfo)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-indoormapinfo
fileName: map-map-indoormapinfo
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > Map Kit（地图服务） > ArkTS API > map（地图显示功能）"
updated: "2026-11-30 07:17:14"
---
# Interface (IndoorMapInfo)

#### 导入模块

```
import { map } from '@kit.MapKit';
```

#### IndoorMapInfo

室内图信息。当进入室内图时，会通过[on](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapeventmanager#onindoormapenter)方法触发回调，并返回[IndoorMapInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-indoormapinfo)类型的实例，从而实现室内导航、楼层切换等功能。

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从版本5.1.1(19)开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.Map.Core

**设备行为差异：** 在5.1.1(19)及之后版本该接口在phone、tablet和PC/2in1均可正常使用，在其他设备中返回801错误码。

**起始版本：** 5.1.1(19)

| **名称** | **类型** | 只读 | 可选 | **说明** |
| --- | --- | --- | --- | --- |
| buildingId | string | 否 | 否 | 表示建筑物的id。 |
| floorNames | string[] | 否 | 否 | 建筑物楼层名称数组。 |
| floorOrders | number[] | 否 | 否 | 建筑楼层顺序数组。 |
| currentFloorName | string | 否 | 否 | 当前展示楼层的名称。 |

**示例：**

```
mapEventManager.on('indoorMapEnter', (indoorMapInfo: map.IndoorMapInfo)=>{
  console.info('indoorMapinfo: ' , indoorMapInfo);
})
```
