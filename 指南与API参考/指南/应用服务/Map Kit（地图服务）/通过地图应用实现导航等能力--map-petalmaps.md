---
title: "通过地图应用实现导航等能力"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-petalmaps
fileName: map-petalmaps
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Map Kit（地图服务）"
updated: "2026-11-30 07:06:53"
---
# 通过地图应用实现导航等能力

#### 场景介绍

从5.0.3(15)开始，支持地图应用首页、搜索地点、查看地点详情、规划路线和进行导航功能；从6.0.1(21)开始，支持地图应用发起打车功能；从6.1.1(24)开始，打开地图应用查看地点详情支持终点描述，支持拉起地图应用离线地图管理页面。

本章节将向您介绍如何打开地图应用实现如下能力：

- 打开地图应用首页
- 打开地图应用搜索地点
- 打开地图应用查看地点详情
- 打开地图应用规划路线
- 打开地图应用进行导航
- 打开地图应用发起打车
- 打开地图应用离线地图管理页面

#### 接口说明

调用地图应用的功能主要通过[petalMaps](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps)命名空间下的[openMapHomePage](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmaphomepage)、[openMapTextSearch](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmaptextsearch)、[openMapPoiDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmappoidetail)、[openMapRoutePlan](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmaprouteplan)、[openMapNavi](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmapnavi)、[openMapTaxi](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmaptaxi)、[openMapOfflineDataManagement](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmapofflinedatamanagement)等接口实现，更多接口及使用方法请参见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps)。

| 接口说明 | 描述 |
| --- | --- |
| [TextSearchParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#textsearchparams) | 文本搜索的参数。 |
| [PoiDetailParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#poidetailparams) | POI详情的参数。 |
| [RoutePlanParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#routeplanparams) | 路线规划的参数。 |
| [NaviParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#naviparams) | 导航的参数。 |
| [TaxiParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#taxiparams) | 打车的参数。 |
| [OfflineDataParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#offlinedataparams) | 离线地图管理参数。 |
| [openMapHomePage](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmaphomepage)(context: [common.Context](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-context)): Promise<void> | 打开地图应用首页。 |
| [openMapTextSearch](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmaptextsearch)(context: [common.Context](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-context), textSearchParams: [TextSearchParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#textsearchparams)): Promise<void> | 打开地图应用搜索地点。 |
| [openMapPoiDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmappoidetail)(context: [common.Context](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-context), poiDetailParams: [PoiDetailParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#poidetailparams)): Promise<void> | 打开地图应用查看地点详情。 |
| [openMapRoutePlan](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmaprouteplan)(context: [common.Context](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-context), routePlanParams: [RoutePlanParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#routeplanparams)): Promise<void> | 打开地图应用规划路线。 |
| [openMapNavi](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmapnavi)(context: [common.Context](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-context), naviParams: [NaviParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#naviparams)): Promise<void> | 打开地图应用进行导航。 |
| [openMapTaxi](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmaptaxi)(context: [common.Context](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-context), taxiParams: [TaxiParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#taxiparams)): Promise<void> | 打开地图应用打车页面。 |
| [openMapOfflineDataManagement](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmapofflinedatamanagement)(context: [common.Context](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-context), offlineDataParams: [OfflineDataParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#offlinedataparams)): Promise<void> | 打开地图应用的离线地图管理页面。 |

#### 地图应用使用的坐标类型

在国内站点，中国大陆使用GCJ02坐标系，中国台湾使用WGS84坐标系。

在海外站点，统一使用WGS84坐标系。坐标系转换参考：[坐标纠偏](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-convert-coordinate)。

#### 开发步骤

导入相关模块

```
import { petalMaps } from '@kit.MapKit';
import { mapCommon } from '@kit.MapKit';
```

#### 打开地图应用首页

通过[openMapHomePage](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmaphomepage)，打开地图应用首页。

```
try {
  await petalMaps.openMapHomePage(this.getUIContext().getHostContext());
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}
```

**图1** 打开地图应用首页

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/EdZiC2MJSM-1D8UlS5kfAw/zh-cn_image_0000002826632747.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFDACAEC44C65B4BB8FF43EF5228EB028ADEC3490519B15EC00F4A033D9A1D10)

#### 打开地图应用进行地点搜索

通过[openMapTextSearch](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmaptextsearch)，传入搜索目标名称，打开地图应用进行地点搜索。

```
try {
  let params: petalMaps.TextSearchParams = {
    destinationName: '云谷'
  };
  await petalMaps.openMapTextSearch(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}
```

**图2** 打开地图应用进行地点搜索

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/yvHhFc_CT0OLuuv-PrZS0g/zh-cn_image_0000002826512805.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=5ADB09C3CAD4BA55CC07D184408603AFDE9638A3D45B03003CA64771EF3958D3)

#### 打开地图应用查看地点详情

通过[openMapPoiDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmappoidetail)，传入地点的经纬度，打开地图应用查看地点详情。

```
try {
  let params: petalMaps.PoiDetailParams = {
    destinationPosition: {
      latitude: 31.968789,
      longitude: 118.798537
    },
    destinationName: '标记点',
    zoom: 17,
    coordinateType: mapCommon.CoordinateType.GCJ02,
    // 可选，系统将自动通过逆地理编码生成描述
    destinationAddress: '这是我选择的演示名称'
  };
  await petalMaps.openMapPoiDetail(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}
```

**图3** 打开地图应用查看地点详情

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/yDXMfOUdRkGQO81U-D0wYg/zh-cn_image_0000002798152810.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7211D1EF9326B10A78132E18F9DD196A4F5DEFCD35E4FE41C426C07B680D1C7)

#### 打开地图应用规划路线

通过[openMapRoutePlan](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmaprouteplan)，传入终点经纬度，打开地图应用规划路线。

```
try {
  let params: petalMaps.RoutePlanParams = {
    destinationPosition: {
      latitude: 31.983015468224288,
      longitude: 118.78058590757131
    }
  };
  await petalMaps.openMapRoutePlan(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}
```

**图4** 打开地图应用规划路线

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/q2MikDyFSrqjU3o-MFIsjw/zh-cn_image_0000002797992882.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=9007D142E47AD09919A3B08466026C3735B980DF7A515BD157AADAE3ADAAD32F)

#### 打开地图应用进行导航

通过[openMapNavi](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmapnavi)，传入终点经纬度，打开地图应用发起导航。

```
try {
  let params: petalMaps.NaviParams = {
    destinationPosition: {
      latitude: 31.983015468224288,
      longitude: 118.78058590757131
    }
  };
  await petalMaps.openMapNavi(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}
```

**图5** 打开地图应用进行导航

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/piFqGBUyQTe3te8YbXB5xw/zh-cn_image_0000002826632749.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=17B4A3CC0B1EB53DF31CD413A9C631F5B9B6DFDBE05632A4541A5CF71AB1ACD9)

#### 打开地图应用打车页面

通过[openMapTaxi](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmaptaxi)，传入终点经纬度，打开地图应用发起打车。

```
try {
  let params: petalMaps.TaxiParams = {
    destinationPosition: {
      latitude: 31.983015468224288,
      longitude: 118.78058590757131
    }
  };
  await petalMaps.openMapTaxi(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}
```

**图6** 打开地图应用进行打车

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/52BJjWmES_u-jyBqLIe8yw/zh-cn_image_0000002826512807.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=15D9D362618B5BBB03F6DA5378EF472C485F2E530785AD523FF4D5639DB42F84)

#### 打开地图应用离线地图管理页面

通过[openMapOfflineDataManagement](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-petal-maps#openmapofflinedatamanagement)，传入离线地图管理参数，打开地图应用离线地图管理页面。

```
try {
  // 打开地图应用手表离线地图管理页面
  let params: petalMaps.OfflineDataParams = {
    scenarios: 'WATCH',
    // 推荐下载离线地图的地区集合
    recommendedRegionIds: ['1026355368865976081']
  };
  await petalMaps.openMapOfflineDataManagement(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}

try {
  // 打开地图应用地图资源（手机离线地图）管理页面
  let params: petalMaps.OfflineDataParams = {
    scenarios: 'PHONE',
    // 推荐下载离线地图的地区集合
    recommendedRegionIds: ['1026355368865976081']
  };
  await petalMaps.openMapOfflineDataManagement(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}

try {
  // 打开地图应用导航语音管理页面
  let params: petalMaps.OfflineDataParams = {
    scenarios: 'VOICE'
  };
  await petalMaps.openMapOfflineDataManagement(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}
```

**图7** 打开地图应用手表离线地图管理页面

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/9FbwAPCVRAylxT5V2YwALw/zh-cn_image_0000002798152812.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BAE7767D1E38D435889D2D96B91EE2C30662F5C1655669A74726B25F370CFCB)

**图8** 打开地图应用地图资源（手机离线地图）管理页面

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/_K3yhFi_TvudX0cswP2h-Q/zh-cn_image_0000002797992884.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=854DE21864CC14359B01D90A656328E683D52B39700594B6EDBB24940F848527)

**图9** 打开地图应用导航语音管理页面

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/CXT5DtAUTWK3fNHNw6Ut5A/zh-cn_image_0000002826632751.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=5876A813C4CA98C5EF109F67E8F9977528A3B45DCD05EF6A30362BB91A0A8BA0)
