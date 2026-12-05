---
title: "旅游住宿应用案例"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/practice-tourist-park-app-architecture-v1-0000001965211653
fileName: practice-tourist-park-app-architecture-v1-0000001965211653
lang: cn
section: "行业解决方案 > 行业分类 > 旅游园区类行业解决方案"
updated: "2026-11-25 03:48:46"
---
# 旅游住宿应用案例

#### 简介

本文档为旅游住宿类HarmonyOS应用的架构设计实践，提供旅游住宿类应用常见的在线预订门票、酒店、停车、餐饮、园区路线导航、商城以及最新官方资讯等功能，帮助开发者快速构建一款旅游住宿类应用。

- Stage开发模型+声明式UI开发范式。
- 应用设备形态只有手机端，规划一个Entry类型HAP包。
- APP大小可控，性能优先，无单独加载模块，模块全部采用HAR包。

#### 应用布局

实践应用框架代码运行图，开发者可以基于框架代码替换相关资源文件，以保证应用良好的使用体验。

|  |  |
| --- | --- |
| 应用首页采用常用的页面导航布局。首页底部导航包括“首页”、“游园”、“地图”、“我的”四个功能入口。首页页面上部是园区海报图，中间是功能入口和园区公告列表。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/_pEmQ3JWS2qR6dNL_GhRLw/zh-cn_image_0000002793251612.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2E010FD044E9AE3904ABDD256F9099C226A63E80A2CB0D0B54F18BFA5A914C8) |

#### 应用架构设计

#### 模块划分

根据行业应用的功能，常见应用功能以及职责划分如下，开发者在实际设计过程中，可以根据模块功能的复杂程度实际情况再进一步细分：

**表1 模块划分**

| 模块名称 | 功能点 |
| --- | --- |
| 首页 | 门票、年卡、酒店、餐饮、停车、商城 |
| 游园 | 路线推荐、乐园资讯、商品推荐 |
| 地图与导航 | 项目地图与导航、项目详情 |
| 我的 | 账户、个人信息、会员、消息中心、我的订单、我的收藏、我的提醒、客服、设置 |

#### 软件视图设计

应用分层模块类型划分指导，参见[分层模块化实践](https://developer.huawei.com/consumer/cn/doc/architecture-guides/practice-common-app-layered-v1-0000001916033058)。

产品定制层：本应用只涉及手机端，设计为一个HAP，包含页面框架、导航、手机独有资源等。

基础特性层：“游园”、“我的” 等功能模块打包为HAR包，被上层产品组件

引用。

公共能力层：本应用将“基础工具”、“DFX”等基础公共模块打包为HAR包被上层业务组件引用，其中路由管理划分到公共组件。

**图1 软件视图**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/2m9lvIvDScmdFCxcOMsiIw/zh-cn_image_0000002793252182.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=48680D505DB04EC595C4DA52C0FD1ED058C94131FE021C79FCC6C5BE8479BA79)

#### 逻辑视图设计

根据本应用功能的模块以及依赖，分解对基础服务以及三方的依赖，逻辑视图如下：

**图2 逻辑视图**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/VJYlh-H0Q56XyKwEKE-qMQ/zh-cn_image_0000002821892499.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=77550D931E82D1F1940148A20B0CB284B3E95F52CFA7665B66098A43E51612F3)

#### 公共关键技术方案

介绍行业应用通用的公共关键技术，详见[公共关键技术方案](https://developer.huawei.com/consumer/cn/doc/architecture-guides/practice-common-app-architecture-v1-0000001944207793)。

#### 行业关键技术方案

#### 园区地图

**功能设计**

- 生成园区整体地图，标记各个项目位置。
- 定位用户位置，进行路径规划，或导航到特定项目。

**方案设计**

- 使用Map Kit（地图服务）实现标记园区区域、标记项目点、路径规划和导航能力。
  - 需要在 HarmonyOS 开发者中心或 DevEco Studio 中开通地图服务并配置应用 ID 后才能正常显示地图；
  - 无法加载地图可能原因：无网络；未完成基本准备工作及指纹配置；未配置 Client ID；地图权限未开通；应用身份校验失败。
- 使用Location Kit（位置服务）实现定位功能。定位功能需要在module.json5添加权限ohos.permission.LOCATION，可以获取到精准位置，精准度在米级别。

**代码参考**

代码详情参见[园区地图代码实现](#section1521332143011)。

#### 应用框架代码

本篇代码非应用的全量代码，只包括应用的部分框架代码。

**框架代码中登录验证，只是UI能力，手机号输入满11位，任意密码可登录，开发者自行补齐相关鉴权认证。**

#### 代码运行环境

**软件要求**

- DevEco Studio 版本：26.0.0.821及以上。
- HarmonyOS SDK/API 版本：26.0.0及以上。

**硬件要求**

- 设备类型：华为手机。
- HarmonyOS 系统：7.0.0及以上。

**环境搭建**

- 安装并配置DevEco Studio，详情请参考工具概述。

#### 代码结构解读

本篇代码非应用的全量代码，只包括脱敏后的应用框架代码，开发者可以通过链接下载全量的框架代码。

整个框架代码结构分为多个HAR包，所有的HAR在同一个IDE工程中维护开发。

features层的HAR分别为AccountCenter，home，MapService，ParkService，PersonalCenter。

```
├──common/src/main/ets                                // 公共能力层（HAR）
│  ├──constants                                       // 常量定义
│  │  ├──BreakpointConstants.ets                      // 断点常量
│  │  ├──CommonConstants.ets                          // 通用常量
│  │  ├──PageConstants.ets                            // 页面常量
│  │  └──StyleConstants.ets                           // 样式常量
│  ├──database                                        // 数据库
│  │  ├──tables
│  │  │  └──AccountTable.ets                          // 账户表
│  │  └──Rdb.ets                                      // RDB数据库操作
│  ├──utils                                           // 工具类
│  │  ├──BreakpointSystem.ets                         // 断点系统管理
│  │  └──Logger.ets                                   // 日志统一管理
│  └──viewmodel                                       // 数据模型
│     ├──AccountInfo.ets                              // 账户model
│     ├──ConstantsInterface.ets                       // 账户表常量model
│     └──MemberShipData.ets                           // 交互数据源model
├──features
│  ├──AccountCenter/src/main/ets/components           // 账号模块（HAR）
│  │  └──LoginPage.ets                                // 登录/注册页
│  ├──home/src/main/ets                               // 首页模块（HAR）
│  │  ├──components
│  │  │  ├──CustomDialogExample.ets                   // 城市乐园级联弹窗
│  │  │  ├──Home.ets                                  // 首页
│  │  │  └──Notice.ets                                // 运营公告页
│  │  └──viewmodel
│  │     └──HomeData.ets                              // 首页数据
│  ├──MapService/src/main/ets/components              // 地图模块（HAR）
│  │  └──MapPage.ets                                  // 地图导览页
│  ├──ParkService/src/main/ets                        // 游园模块（HAR）
│  │  ├──components
│  │  │  ├──CardPage.ets                              // 卡包页
│  │  │  ├──ParkVisiting.ets                          // 游园页
│  │  │  └──TravelTips.ets                            // 旅游攻略页
│  │  └──viewmodel
│  │     └──ParkingVisitingData.ets                   // 游园数据
│  └──PersonalCenter/src/main/ets                     // 我的模块（HAR）
│     ├──components
│     │  ├──AboutApp.ets                              // 关于页
│     │  ├──AppSettingPage.ets                        // 设置页
│     │  ├──MessagePage.ets                           // 消息页
│     │  ├──Personal.ets                              // 我的页
│     │  └──PersonalCenter.ets                        // 个人中心二级页面
│     └──viewmodel
│        └──PersonalData.ets                          // 个人中心数据
└──phone/src/main/ets                                 // 主入口（HAP）
   ├──entryability
   │  └──EntryAbility.ets                             // 入口Ability
   ├──entrybackupability
   │  └──EntryBackupAbility.ets                       // 备份Ability
   ├──pages
   │  ├──MainPage.ets                                 // 主页面
   │  └──SplashPage.ets                               // 开屏页
   └──viewmodel
      └──MainPageData.ets                             // 主页model
```

#### 园区地图代码实现

地图页使用 Map Kit 的 MapComponent 组件显示景区地图，通过 mapOptions 设置地图中心点与缩放层级，并在地图初始化回调中获取地图控制器。

```
// Initialize the map with the MapComponent
MapComponent({ mapOptions: this.mapOption, mapCallback: this.callback });
```

地图初始化完成后，在回调中获取地图控制器，通过 setPadding 设置地图内容边距以避开顶部悬浮区域，创建带标题与简介的初始标记，并注册标记点击事件，点击标记时弹出底部导航面板。

```
// Callback invoked when the map is initialized
this.callback = async (err, mapController) => {
  if (!err) {
    // Get the map controller to operate the map
    this.mapController = mapController;
    let padding: mapCommon.Padding = {
      left: 16,
      top: this.topRectHeight + 16,
      right: 16,
      bottom: 100
    };
    this.mapController.setPadding(padding)
    let markerOptions: mapCommon.MarkerOptions = {
      position: {
        latitude: this.latitude,
        longitude: this.longitude
      },
      rotation: 0,
      visible: true,
      zIndex: 0,
      alpha: 1,
      anchorU: 0.5,
      anchorV: 1,
      clickable: true,
      draggable: true,
      flat: false
    };

    // ...

    // Create the initial marker
    this.marker = await this.mapController.addMarker(markerOptions);
    const context = this.getUIContext().getHostContext();
    if (context) {
      this.marker.setTitle(context.resourceManager.getStringSync($r('app.string.map_marker_initial').id));
      this.marker.setSnippet(context.resourceManager.getStringSync($r('app.string.map_marker_initial_snippet').id));
    }
    this.marker.setClickable(true);

    this.addBasicPoints();
    // ...

    this.mapController.on('markerClick', (marker) => {
      // ...
      this.distinction = marker.getTitle();
      this.distinclat = marker.getPosition().latitude;
      this.distinclon = marker.getPosition().longitude;
      this.isShow = true;
    });
  }
};
```

景区内的瀑布、玻璃观景台等景点通过遍历景点坐标列表批量添加自定义图标标记，并设置标题与预订简介。

```
async addBasicPoints() {
  const context = this.getUIContext().getHostContext();
  if (!context) {
    return;
  }
  const resourceManager = context.resourceManager;
  const scenicSpots: ScenicSpot[] = [
    {
      latitude: 31.891836,
      longitude: 118.876121,
      titleId: $r('app.string.map_waterfall').id
    },
    // ...
    {
      latitude: 31.901373,
      longitude: 118.877293,
      titleId: $r('app.string.map_glass_deck').id
    }
  ];
  for (let spot of scenicSpots) {
    let markerOptions: mapCommon.MarkerOptions = {
      position: {
        latitude: spot.latitude,
        longitude: spot.longitude
      },
      rotation: 0,
      visible: true,
      zIndex: 0,
      alpha: 1,
      anchorU: 0.5,
      anchorV: 1,
      clickable: true,
      draggable: true,
      flat: false,
      icon: $r('app.media.startIcon')
    };
    // Create a marker for the scenic spot
    let marker = await this.mapController?.addMarker(markerOptions) as map.Marker;
    marker.setTitle(resourceManager.getStringSync(spot.titleId));
    marker.setSnippet(resourceManager.getStringSync($r('app.string.map_reserve_snippet').id));
    marker.setClickable(true);
  }
}
```

点击标记后弹出底部导航面板，点击开始导航按钮后通过 Want 拉起华为地图应用，携带目的地经纬度与名称发起导航。

```
.onClick(() => {
  let petalMapWant: Want = {
    bundleName: 'com.huawei.hmos.maps.app',
    uri: 'maps://navigation',
    parameters: {
      linkSource: 'com.example.touristparkdemo',
      destinationLatitude: this.distinclat,
      destinationLongitude: this.distinclon,
      destinationName: this.distinction,
      vehicleType: 0
    }
  };
  const context = this.getUIContext().getHostContext() as common.UIAbilityContext;
  context.startAbility(petalMapWant);
})
```

点击路线管理按钮时，使用 Map Kit 的 navi 接口发起驾车路径规划，将返回的路线坐标点按比例抽稀后绘制为地图折线。

```
async getRoutes() {
  try {
    let result: navi.RouteResult;
    this.drivingRouteParams.origins = this.marker?.getPosition() ? [this.marker?.getPosition()] : [];
    this.drivingRouteParams.destination = { latitude: 31.904083, longitude: 118.88457 };
    result = await navi.getDrivingRoutes(this.drivingRouteParams);
    result.routes[0].steps.forEach(async (step) => {
      this.routes.push({
        distance: step.distance,
        distanceDescription: step.distanceDescription,
        duration: step.duration,
        durationDescription: step.durationDescription,
        durationInTraffic: step.durationInTraffic,
        durationInTrafficDescription: step.durationInTrafficDescription
      });
      step.roads.forEach((road) => {
        road.polyline.forEach((polyline) => {
          this.points.push(polyline);
        });
      });
    });
    const points = result.routes[0].overviewPolyline == null ? this.points : result.routes[0].overviewPolyline;
    if (points.length >= 1000) {
      this.polylineOption.points = points.filter((_, index) => index % 50 === 0 || index === points.length - 1);
    } else {
      this.polylineOption.points = points.filter((_, index) => index % 2 === 0 || index === points.length - 1);
    }
    if (this.mapPolyline) {
      this.mapPolyline.setPoints(this.polylineOption.points);
    } else {
      this.mapPolyline = await this.mapController?.addPolyline(this.polylineOption);
    }
  } catch (err) {
    Logger.error('naviDemo', 'getDrivingRoutes fail err =' + JSON.stringify(err));
  }
}
```

#### 示例代码

[旅游住宿应用案例示例代码](https://gitcode.com/scenario_samples/TouristParkDemo)
