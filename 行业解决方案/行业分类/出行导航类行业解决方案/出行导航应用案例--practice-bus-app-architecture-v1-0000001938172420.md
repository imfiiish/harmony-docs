---
title: "出行导航应用案例"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/practice-bus-app-architecture-v1-0000001938172420
fileName: practice-bus-app-architecture-v1-0000001938172420
lang: cn
section: "行业解决方案 > 行业分类 > 出行导航类行业解决方案"
updated: "2026-11-17 07:08:16"
---
# 出行导航应用案例

#### 简介

本文档为出行导航类HarmonyOS应用的架构设计实践，提供常见的乘车码、路线查询、获取地理位置等功能，帮助开发者快速构建一款出行导航类应用。

- Stage开发模型+声明式UI开发范式。
- 应用只部署在手机端，规划一个Entry类型HAP包。

#### 应用布局

实践应用框架代码运行图，开发者可以基于框架代码替换相关资源文件，以保证应用良好的使用体验。

|  |  |
| --- | --- |
| 首页采用各类APP常用的页面导航布局，底部通过Tabs组件设置导航样式。行业特色功能页面，如：乘车码、路径规划、爱心乘车等功能。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/PBHx2gG1TKqG2354jsxLLQ/zh-cn_image_0000002820113583.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4BCCE4CD24FA35713CA762023096FA16ADAA767D9DBDF38CC5B109E6104E7C0) |

#### 应用架构设计

#### 模块划分

根据行业应用的功能，按照高内聚，低耦合的原则，出行导航类应用常见功能以及职责划分模块如下，开发者在实际设计过程中，可以根据模块的复杂程度实际情况再进一步细分：

| **模块名称** | **功能点** |
| --- | --- |
| 首页 | 线路展示，路径规划，城市选择，爱心乘车，扫一扫 |
| 优惠 | 充值优惠，通勤优惠包 |
| 乘车 | 登录，生成二维码 |
| 我的 | 登录，设置，卡包，乘车记录，个人信息 |

#### 软件视图设计

应用分层模块类型划分指导，参见[分层模块化实践](https://developer.huawei.com/consumer/cn/doc/architecture-guides/practice-common-app-layered-v1-0000001916033058)。

- 产品定制层：作为扫码乘车为核心功能的应用，当前仅支持手机版本，只需要一个HAP包。
- 基础特性层：将“首页”、“个人中心”、“乘车”等功能模块打包为HAR包被上层产品组件引用。
- 公共能力层：将“乘车码”、“地图”、“人脸识别”、“Web组件”等基础公共模块打包为HAR包被上层业务组件引用。
  如果APP中有城市互通的场景，即在主APP中会集成其他城市等城市互通SDK，方便使用主地铁APP在其他城市乘坐地铁公交，可以考虑将其他城市提供的模块设计成HSP包，按需实现加载，减少主包体积。

组件间依赖说明：上层组件可依赖下层，不建议跨层依赖、反向依赖、横向依赖。

**图1**软件视图 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/51ahQcWQTK6SYDl1s7Vkfw/zh-cn_image_0000002820196183.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA71D05A7E0FDEB57A71A1D74BF98CAD5641BB791CBDB8B4A80BFF42B84FC5EE)

#### 逻辑视图设计

根据本应用功能的模块以及依赖，分解对基础服务以及三方的依赖，逻辑视图如下：

**图2**逻辑视图 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/65I8No-xQraQPWS3E9tsqQ/zh-cn_image_0000002820196609.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=B40BCEC4B584499323FA1724EDC26B76878D15581EA420C2FB93C8E9A1B321B0)

#### 行业关键技术方案

#### 定位技术方案

**功能设计**

出行导航类应用中，会需要获取设备当前的定位，用于定位当前所在城市、推荐附近的地铁站点、公交站点等，获取设备当前定位可使用HarmonyOS的[Location Kit（位置服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/location-kit)能力。

**方案设计**

- 使用Location Kit（位置服务）获取设备的位置信息能力，应用无需集成SDK，不影响包大小，开发者不用考虑升级。
- 应用通过调用Location Kit的decode的相关接口获取设备的位置信息，Location Kit将位置相关信息结果返回。

应用在使用Location Kit系统能力前，需要检查是否已经获取用户授权访问设备位置信息。如未获得授权，可以向用户申请需要的位置权限。

系统提供的定位权限有：

- ohos.permission.LOCATION：用于获取精准位置，精准度在米级别。
- ohos.permission.APPROXIMATELY_LOCATION：用于获取模糊位置，精确度为5公里。
- ohos.permission.LOCATION_IN_BACKGROUND：用于应用切换到后台仍然需要获取定位信息的场景。

权限可参见[应用权限列表](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all)。

**代码参考**

代码详情参见获取城市位置代码实现。

#### 路径规划技术方案

**功能设计**

出行导航类应用中，搜索起点和终点之间的路径规划是一个常用的功能，可以使用HarmonyOS的Map Kit提供的[navi（导航）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-navi-api)实现路径规划相关的功能。

**方案设计**

- 开发者先登录HarmonyOS开发者中心，完成地图相关的配置，参考开发准备。
- 使用Map Kit（地图服务）中的navi模块，应用无需集成SDK，不影响包大小，开发者不用考虑升级。
- 开发者调用navi模块提供的接口，可以实现路径规划、批量算路、轨迹绑路功能。

**代码参考**

代码详情参见路径规划代码实现。

#### HSP动态加载技术方案

**功能设计**

部分出行导航类应用，会包含异地出行的能力，通过集成其他城市提供的城市互通SDK，满足使用该APP在其他城市出行（扫码乘车等）的需求，由于该场景，不是常用高频场景，且包含的城市互通数量较多，如果都集成在整个APP中，对整体APP包体大小会有影响，建议可以将城市互通模块设计为HSP包，在实际使用异地出行功能时再进行按需加载。

**方案设计**

可以通过HarmonyOS提供的HSP实现按需加载，参考按需加载模块，在包结构可参考下图，将城市A提供的特有的HAR模块封装成HSP，其他城市提供的模块参考处理，如果有可复用的公共依赖模块，可以将公共模块用HSP模块壳封装，供按需加载模块城市HSP集成使用。

**图3**按需加载包结构设计示意图 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/-bBsqswQS2ycPi6BWTw1bA/zh-cn_image_0000002791400146.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=81B04D2F1B1AC0F60306F925AFCE27F5DC733CFDFD351702866092999F87151F)

#### 行业创新设计

结合HarmonyOS，针对行业的创新场景设计，开发者可以参考行业创新设计方案，实现创新场景代码。

#### 应用框架代码

本篇代码非应用的全量代码，只包括应用的部分框架代码。

框架代码中登录验证模块，只是UI能力，手机号位数满足条件，任意密码可登录，开发者自行补齐相关校验。

#### 代码运行环境

**软件要求**

- 本示例基于API Version 24 Release及以上版本进行开发与验证。
- 本示例需要使用DevEco Studio 6.1.1 Release及以上版本进行编译运行。

**硬件要求**

- 设备类型：华为手机。
- HarmonyOS系统：HarmonyOS 6.1.1 Release及以上。

**环境搭建**

- 安装DevEco Studio，详情请参考使用指南。

**运行说明**

本示例需要[开通地图服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-config-agc#开通地图服务)，并进行相应配置，具体步骤如下：

- 登录HarmonyOS开发者中心网站，选择“我的项目”。
- 在项目列表中找到您的项目，在项目下的应用列表中选择需要开通“地图服务”的应用。
- 选择开放能力管理，找到“地图服务”开关，打开开关。
- 确认已经开启“地图服务”开放能力，并完成手动签名。

#### 代码结构解读

本篇代码非应用全量代码，只包括脱敏后的应用框架代码，开发者可以通过链接下载全量的框架代码。

整个框架代码所有的模块包在同一个IDE工程中维护开发。

结构图中展示了应用的全部模块结构：

- Common层：公共能力，包含数据管理，工具等。
- Account：登录注册页面。
- Home：首页面，首页UI模型，首页模块常量，以及加载资源。
- Pay：二维码页面，乘车码生成。
- Personal：我的页面，包括常用功能及更多功能，登陆注册及设置中心。
- Travel：路径规划。
- CityCode：以南京为例，展示当前城市乘车码。
- OtherCityCode：展示其他城市乘车码。

```
├── common/src/main/ets
│   ├── components                       // 基础组件
│   │   ├── CommonWeb.ets                // 通用web
│   │   └── LocalList.ets                // 本地生活列表组件
│   ├── constants                        // 通用常量
│   │   ├── BreakpointConstants.ets      // 断点
│   │   ├── CommonConstants.ets          // 通用常量
│   │   └── StyleConstants.ets           // 通用样式
│   ├── utils                            // 通用工具类
│   │   ├── BreakpointSystem.ets         // 断点系统管理
│   │   ├── CommonDataSource.ets         // 通用数据管理
│   │   ├── HttpUtil.ets                 // http请求
│   │   └── Logger.ets                
│   └── viewmodel                        // 数据模型
│       ├── CodeModel.ets                // 二维码model
│       ├── ConstantsInterface.ets       // 数据库model
│       ├── LocalDataModel.ets           // 本地生活model
│       └── RouterClass.ets              // 路径规划model
├── rideCode
│   ├── cityCode/src/main/ets/pages
│   │   └── PageCode.ets                 // 南京二维码页面
│   └── otherCityCode/src/main/ets/pages
│       └── OtherCode.ets                // 其他城市二维码页面
├── features
│   ├── account/src/main/ets
│   │   ├── components
│   │   │   ├── AccountShared.ets        // 验证码生成与公共样式
│   │   │   ├── LoginPage.ets            // 登录页面
│   │   │   └── VerifyPage.ets           // 注册页面
│   │   ├── database
│   │   │   ├── tables                   // 数据库表
│   │   │   │   └── AccountTable.ets     // 账户表
│   │   │   └── Rdb.ets                  // rdb数据库
│   │   └── viewmodel
│   │       └── AccountInfo.ets          // 账户数据
│   ├── home/src/main/ets
│   │   ├── components
│   │   │   ├── Home.ets                 // 首页
│   │   │   └── Notice.ets               // 地铁运营公告
│   │   └── viewmodel
│   │       ├── HomeData.ets             // 首页数据
│   │       ├── LocalLifeViewModel.ets   // 本地生活model
│   │       └── MockData.ets             // 模拟数据
│   ├── pay/src/main/ets/components
│   │   └── PayPage.ets                  // 付款页
│   ├── personal/src/main/ets
│   │   ├── components
│   │   │  ├── AboutApp.ets              // 关于
│   │   │  ├── ChangePhone.ets           // 更换手机号
│   │   │  ├── ChangePsd.ets             // 更换密码
│   │   │  ├── IconButton.ets            // 图标按钮
│   │   │  ├── MyCardCase.ets            // 我的卡包
│   │   │  ├── Personal.ets              // 个人中心
│   │   │  ├── PersonCenter.ets          // 个人信息
│   │   │  ├── PrivacyDataInventory.ets  // 隐私数据清单
│   │   │  ├── PrivacyPolicy.ets         // 隐私政策
│   │   │  ├── RecordShared.ets          // 记录页共享样式
│   │   │  ├── ThirdPartSharing.ets      // 第三方共享清单
│   │   │  ├── TransactionRecord.ets     // 交易记录
│   │   │  ├── TravelRecord.ets          // 行程记录
│   │   │  └── UserAgreements.ets        // 用户协议
│   │   ├── constants
│   │   │   └── PersonalConstants.ets    // 个人中心常量
│   │   └── viewmodel
│   │       ├── IconButtonModel.ets      // 图标按钮model
│   │       ├── MineListModel.ets        // 个人数据model
│   │       ├── PersonalData.ets         // 个人数据model
│   │       └── QuitLoginDialog.ets      // 退出登录弹窗
│   └── travel/src/main/ets
│       └── components
│           ├── MapPage.ets              // 地图页
│           └── RouterPlan.ets           // 路径规划
└── product
    └── phone/src/main/ets
        ├── constants
        │   ├── CommonConstants.ets       // 页面常量
        │   └── PageConstants.ets         // 页面常量
        ├── entryability
        │   └── EntryAbility.ets
        ├── pages
        │   ├── AppointmentHistory.ets     // 预约历史
        │   ├── AppSettingPage.ets         // 设置页面
        │   ├── DrivingPage.ets 
        │   ├── MainPage.ets               // 首页
        │   ├── Reservation.ets            // 爱心预约
        │   ├── SplashPage.ets             // 开屏页面
        │   └── WebPage.ets                // Web页面
        ├── utils
        │   ├── GlobalContext.ets          // 工具类
        │   ├── Logger.ets                 // 日志
        │   └── PreferencesUtil.ets        // 工具类
        ├── view
        │   └── CustomDialogComponent.ets  // 隐私弹窗组件
        └── viewmodel
            └── MainPageData.ets           // 主页model
```

#### 获取城市位置代码实现

通过使用[Location Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/location-kit)能力获取当前位置信息。

```
async getRoutes() {
  if (!this.startMarker || !this.endMarker) {
    this.getRoutesLoading = false;
    hilog.warn(0x0000, 'RouteQuery', 'getRoutes aborted, startMarker: %{public}d, endMarker: %{public}d',
      this.startMarker !== undefined ? 1 : 0, this.endMarker !== undefined ? 1 : 0);
    return;
  }
  try {
    this.routes = [];
    this.points = [];
    let result: navi.RouteResult;
    const startLatLng = this.startMarker.getPosition();
    const endLatLng = this.endMarker.getPosition();
    hilog.info(0x0000, 'RouteQuery',
      'calling navi, class: %{public}d, start: (%{public}s, %{public}s), end: (%{public}s, %{public}s)',
      this.activeRouterClassIndex, startLatLng.latitude.toString(), startLatLng.longitude.toString(),
      endLatLng.latitude.toString(), endLatLng.longitude.toString());
    if (this.activeRouterClassIndex === 0) {
      this.drivingRouteParams.origins = startLatLng ? [startLatLng] : [];
      this.drivingRouteParams.destination = endLatLng ? endLatLng : { latitude: 39.9, longitude: 116.4 };
      result = await navi.getDrivingRoutes(this.drivingRouteParams);
    } else {
      this.routeParams.origins = startLatLng ? [startLatLng] : [];
      this.routeParams.destination = endLatLng ? endLatLng : { latitude: 39.9, longitude: 116.4 };
      result = this.activeRouterClassIndex === 1 ? await navi.getCyclingRoutes(this.routeParams) :
        await navi.getWalkingRoutes(this.routeParams);
    }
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
    const POINTS = result.routes[0].overviewPolyline == null ? this.points : result.routes[0].overviewPolyline;
    this.polylineOption.points = POINTS.filter((item, index) => index % 2 === 0 || index === POINTS.length - 1);
    if (this.mapPolyline) {
      this.mapPolyline.setPoints(this.polylineOption.points);
    } else {
      this.mapPolyline = await this.mapController?.addPolyline(this.polylineOption);
    }
    this.fitCamera();
    this.getRoutesLoading = false;
    hilog.info(0x0000, 'RouteQuery',
      'getRoutes done, routes: %{public}d, steps: %{public}d, points: %{public}d',
      result.routes.length, result.routes[0].steps.length, this.polylineOption.points.length);
  } catch (err) {
    this.getRoutesLoading = false;
    const error = err as BusinessError;
    hilog.error(0x0000, 'RouteQuery', 'getRoutes failed: %{public}d %{public}s', error.code, error.message);
  }
}
```

#### 路径规划代码实现

使用[Map kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-kit-guide)能力实现创建地图、位置搜索和在地图上绘制路线。通过MapComponent地图组件在页面中放置地图。MapComponentController是地图组件的主要功能入口类，用来操作地图，与地图有关的所有方法从此处接入。它所承载的工作包括：地图类型切换（如标准地图、空地图）、改变地图状态（中心点坐标和缩放级别）、添加点标记（Marker）、绘制几何图形（MapPolyline）、各类事件监听等。

```
getLocationInfo(): void {
  const sysLang: string = i18n.System.getSystemLanguage();
  const locale: string = sysLang.indexOf('zh') === 0 ? 'zh' : 'en';
  const requestInfo: geoLocationManager.LocationRequest = {
    'priority': geoLocationManager.LocationRequestPriority.FIRST_FIX,
    'timeInterval': 0,
    'distanceInterval': 0,
    'maxAccuracy': 0
  };
  let fallbackTimer: number = -1;
  const locationChange = (location: geoLocationManager.Location): void => {
    hilog.info(0x0000, 'RouteQuery', 'locationChange, lat: %{public}s, lon: %{public}s',
      location.latitude.toString(), location.longitude.toString());
    clearTimeout(fallbackTimer);
    // Reverse geocoding
    try {
      if (geoLocationManager.isGeocoderAvailable()) {
        const reverseGeocodeRequest: geoLocationManager.ReverseGeoCodeRequest = {
          'latitude': location.latitude,
          'longitude': location.longitude,
          'maxItems': 1,
          'locale': locale
        };
        this.latitude = location.latitude;
        this.longitude = location.longitude;
        try {
          geoLocationManager.getAddressesFromLocation(reverseGeocodeRequest, (err, data) => {
            if (err) {
              hilog.error(0x0000, 'RouteQuery', 'reverse geocode error: %{public}d', err.code);
              geoLocationManager.off('locationChange', locationChange);
            } else {
              this.city = (data[0].locality + '') || '';
              AppStorage.setOrCreate(FIRST_SELECT_CITY_KEY, data[0].locality + '');
              this.localArea = data[0].placeName + '';
              hilog.info(0x0000, 'RouteQuery', 'reverse geocode done, localArea: %{public}s}', this.localArea);
              geoLocationManager.off('locationChange', locationChange);
            }
          });
        } catch (err) {
          geoLocationManager.off('locationChange', locationChange);
        }
      } else {
        hilog.info(0x0000, 'RouteQuery', 'geocoder unavailable');
      }
    } catch (err) {
      geoLocationManager.off('locationChange', locationChange);
    }
  };
  try {
    geoLocationManager.on('locationChange', requestInfo, locationChange);
    geoLocationManager.getCurrentLocation().then(async (location) => {
      const address = await geoLocationManager.getAddressesFromLocation({
        longitude: location.longitude,
        latitude: location.latitude,
        locale: locale
      });
      this.city = address[0].locality + '';
    });
    // Fallback: if no location fix arrives in time (e.g. emulator without GNSS),
    // use the default city so route planning still works
    fallbackTimer = setTimeout(() => {
      if (this.latitude === 0) {
        const context = this.getUIContext().getHostContext();
        const defaultCity: string = context ?
          context.resourceManager.getStringSync($r('app.string.default_city').id) : '';
        this.latitude = 39.9;
        this.longitude = 116.4;
        this.city = defaultCity;
        this.localArea = defaultCity;
        AppStorage.setOrCreate(FIRST_SELECT_CITY_KEY, defaultCity);
        hilog.info(0x0000, 'RouteQuery', 'no location fix, fallback to default city applied');
      }
    }, 6000);
  } catch (err) {
    geoLocationManager.off('locationChange');
  }
}
```

开发者可以基于此示例代码，使用[位置搜索](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-location-services)能力，查找相关POI，根据响应替换本地数据，基于更新后的数据，使用[地图绘制能力](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-drawing)，在地图上设置图标，效果更好。

#### 示例代码

[出行导航应用案例示例代码](https://gitcode.com/scenario_samples/TravelSolutionDemo)
