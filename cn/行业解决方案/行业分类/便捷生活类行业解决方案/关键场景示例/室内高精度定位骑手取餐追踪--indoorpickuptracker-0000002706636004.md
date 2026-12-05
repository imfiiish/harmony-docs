---
title: "室内高精度定位骑手取餐追踪"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/indoorpickuptracker-0000002706636004
fileName: indoorpickuptracker-0000002706636004
lang: cn
section: "行业解决方案 > 行业分类 > 便捷生活类行业解决方案 > 关键场景示例"
updated: "2026-11-06 04:58:21"
---
# 室内高精度定位骑手取餐追踪

#### 场景介绍

外卖配送类应用中，骑手经常需要进入商场内的奶茶店、餐饮店取餐。传统GNSS定位在室内无信号覆盖，导致无法准确判断骑手是否到达商家位置，到店校验误差大、取餐体验差。

本示例基于[Location Kit室内高精度定位](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/location-apply-open-capability#室内高精度定位)能力，实现骑手在商场、高铁站等室内场所的精准定位，定位精度约10~20米并支持楼层识别；结合[MapComponent（地图组件）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-mapcomponent)展示商家与骑手实时位置标记，通过坐标转换在华为地图上精准更新骑手位置，并完成到店距离校验，解决室内取餐场景定位不准的核心痛点。

同时提供"周边服务"能力：骑手在取餐等待间隙，可通过首页标题栏入口查找附近3公里内的换电站、卫生间、充电宝等配套设施，基于Map Kit地点搜索服务获取周边POI，并通过Web组件渲染列表。

本示例包含以下场景：

- 运行时定位权限申请：先查后请，用户拒绝后引导二次授权。
- 室内高精度定位持续追踪：订阅位置变化，坐标系转换后实时更新骑手标记。
- 页面回前台位置刷新：单次定位立即刷新骑手当前位置；系统语言切换后重新加载订单文案。
- 地图展示与自定义标记：地图组件展示商家与骑手位置，自定义标记图标。
- 到店取餐距离校验：计算骑手与商家距离，校验是否到店。
- 一键拨号：快速联系商家或顾客。
- 周边服务设施搜索与展示：搜索附近换电站、卫生间、充电宝并用网页渲染列表。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/UPpCcIhVTS24iSU5S7chJA/zh-cn_image_0000002809456071.png?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=9711A59EA6AFFC7FE266CE64E5E2557F840D8ECBD943FCA03E0370C95DDB8042)

#### 实现思路

1. 运行时定位权限申请
  通过[abilityAccessCtrl](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-abilityaccessctrl)创建AtManager，先查询权限的已授权状态。
  ```
  async checkAccessToken(permission: Permissions): Promise<boolean> {
    const atManager = abilityAccessCtrl.createAtManager();
    try {
      const bundleInfo: bundleManager.BundleInfo =
        await bundleManager.getBundleInfoForSelf(bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION);
      const appInfo: bundleManager.ApplicationInfo | undefined = bundleInfo.appInfo;
      if (!appInfo) {
        return false;
      }
      const tokenId: number = appInfo.accessTokenId;
      const grantStatus: abilityAccessCtrl.GrantStatus = await atManager.checkAccessToken(tokenId, permission);
      return grantStatus === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED;
    } catch (err) {
      console.error(`check access token failed: ${JSON.stringify(err)}`);
      return false;
    }
  }
  ```
  采用"先查后请"的最佳实践：已授权则直接开启持续定位，避免重复弹窗；未授权时通过requestPermissionsFromUser一次性向用户申请模糊位置与精准位置权限。
  ```
  async requestLocationPermission(): Promise<void> {
    const context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    if (!context) {
      return;
    }
    const permissions: Permissions[] = [
      'ohos.permission.APPROXIMATELY_LOCATION',
      'ohos.permission.LOCATION'
    ];
    let allGranted = true;
    for (let i = 0; i < permissions.length; i++) {
      if (!await this.checkAccessToken(permissions[i])) {
        allGranted = false;
        break;
      }
    }
    if (allGranted) {
      this.onLocationPermissionGranted();
      return;
    }
    const atManager = abilityAccessCtrl.createAtManager();
    try {
      const result: PermissionRequestResult = await atManager.requestPermissionsFromUser(context, permissions);
      allGranted = true;
      for (let i = 0; i < result.authResults.length; i++) {
        if (result.authResults[i] !== 0) {
          allGranted = false;
          break;
        }
      }
      if (allGranted) {
        this.onLocationPermissionGranted();
      } else {
        this.showPermissionGuideDialog(context, permissions);
      }
    } catch (err) {
      console.error(`request permission failed: ${JSON.stringify(err)}`);
    }
  }
  ```
  用户拒绝后系统不会再弹出授权弹窗，此时弹出引导对话框说明定位用途，用户选择"去开启"后通过requestPermissionOnSetting二次拉起权限设置弹窗引导授权。
  ```
  async showPermissionGuideDialog(context: common.UIAbilityContext, permissions: Permissions[]): Promise<void> {
    try {
      const result = await this.getUIContext().getPromptAction().showDialog({
        title: $r('app.string.dialog_permission_title'),
        message: $r('app.string.dialog_permission_message'),
        buttons: [
          { text: $r('app.string.dialog_cancel'), color: '#999999' },
          { text: $r('app.string.dialog_go_settings'), color: '#1B9CFF' }
        ]
      });
      if (result.index === 1) {
        this.requestPermissionOnSetting(context, permissions);
      }
    } catch (err) {
      console.error(`show permission guide dialog failed: ${JSON.stringify(err)}`);
    }
  }
  
  async requestPermissionOnSetting(context: common.UIAbilityContext, permissions: Permissions[]): Promise<void> {
    const atManager = abilityAccessCtrl.createAtManager();
    try {
      const grantStatusList: Array<abilityAccessCtrl.GrantStatus> =
        await atManager.requestPermissionOnSetting(context, permissions);
      let allGranted = true;
      for (let i = 0; i < grantStatusList.length; i++) {
        if (grantStatusList[i] !== abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED) {
          allGranted = false;
          break;
        }
      }
      if (allGranted) {
        this.onLocationPermissionGranted();
      }
    } catch (err) {
      console.error(`request permission on setting failed: ${JSON.stringify(err)}`);
    }
  }
  ```
2. 室内高精度定位持续追踪
  通过[geoLocationManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-geolocationmanager)的on('locationChange')订阅位置变化，请求间隔10秒，locationScenario设置为导航场景，系统自动融合GNSS、网络定位与室内高精度定位技术，骑手在商场内可获取10~20米精度的位置信息。
  ```
  startLocationTracking(): void {
    try {
      const request: geoLocationManager.ContinuousLocationRequest = {
        interval: LOCATION_INTERVAL,
        locationScenario: geoLocationManager.UserActivityScenario.NAVIGATION
      };
      geoLocationManager.on('locationChange', request, this.locationCallback);
    } catch (err) {
      console.error(`start location tracking failed: ${JSON.stringify(err)}`);
    }
  }
  
  stopLocationTracking(): void {
    try {
      geoLocationManager.off('locationChange', this.locationCallback);
    } catch (err) {
      console.error(`stop location tracking failed: ${JSON.stringify(err)}`);
    }
  }
  ```
  定位结果为WGS84坐标系，在华为地图上展示前需转换为GCJ02坐标系，避免约500米的坐标偏移。回调中完成坐标转换：首次定位时保存当前位置、更新骑手标记并移动相机；后续位移超过阈值时才更新标记，减少不必要的刷新。
  ```
  private locationCallback = (location: geoLocationManager.Location): void => {
    const wgs84: mapCommon.LatLng = {
      latitude: location.latitude,
      longitude: location.longitude
    };
    const gcj02 = map.convertCoordinateSync(
      mapCommon.CoordinateType.WGS84,
      mapCommon.CoordinateType.GCJ02,
      wgs84
    );
    const newLat = gcj02.latitude;
    const newLng = gcj02.longitude;
    if (!this.isLocationReady) {
      this.currentLat = newLat;
      this.currentLng = newLng;
      this.wgsLat = location.latitude;
      this.wgsLng = location.longitude;
      this.isLocationReady = true;
      this.updateRiderMarker(newLat, newLng);
      this.moveCameraToMerchant();
    } else {
      const distance = haversineDistance(this.currentLat, this.currentLng, newLat, newLng);
      if (distance >= DISTANCE_THRESHOLD) {
        this.currentLat = newLat;
        this.currentLng = newLng;
        this.wgsLat = location.latitude;
        this.wgsLng = location.longitude;
        this.updateRiderMarker(newLat, newLng);
      }
    }
  };
  ```
3. 页面回前台位置刷新
  页面每次展示时通过onPageShow恢复地图显示并发起一次定位，立即刷新骑手当前位置；onPageShow中同时对比应用首选语言，检测到系统语言变化后调用refreshOrderData重建订单数据，让商家名称、地址、备注等通过getStringSync缓存的字符串同步切换语言；页面隐藏时停止持续定位，降低功耗。
  ```
  onPageShow(): void {
    if (i18n.System.getAppPreferredLanguage() !== this.lastLocale) {
      this.refreshOrderData();
    }
    if (this.mapController) {
      this.mapController.show();
    }
    if (this.hasLocationPermission) {
      this.getCurrentLocation();
    }
  }
  
  refreshOrderData(): void {
    const context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    if (!context) {
      return;
    }
    this.order = createMockOrder(context);
    this.countdown = this.order.estimatedTime;
    this.myLocationTitle = context.resourceManager.getStringSync($r('app.string.marker_my_location').id);
    this.lastLocale = i18n.System.getAppPreferredLanguage();
  }
  
  onPageHide(): void {
    if (this.mapController) {
      this.mapController.hide();
    }
    this.stopLocationTracking();
  }
  
  aboutToDisappear(): void {
    this.stopLocationTracking();
  }
  ```
  单次定位以定位精度为优先策略，结果交给持续定位回调统一处理；调用前通过hasLocationPermission守卫检查授权状态，未授权时不调用定位接口。
  ```
  getCurrentLocation(): void {
    try {
      const request: geoLocationManager.SingleLocationRequest = {
        locatingPriority: geoLocationManager.LocatingPriority.PRIORITY_ACCURACY,
        locatingTimeoutMs: 10000
      };
      geoLocationManager.getCurrentLocation(request, (err: BusinessError, location: geoLocationManager.Location) => {
        if (!err && location) {
          this.locationCallback(location);
        }
      });
    } catch (err) {
      console.error(`get current location failed: ${JSON.stringify(err)}`);
    }
  }
  ```
4. 地图展示与自定义标记
  初始化地图配置：中心点为商家坐标、缩放级别15，开启"我的位置"与比例尺控件；地图回调中获取MapComponentController控制器，添加商家标记后触发定位权限申请。
  ```
  this.mapOptions = {
    position: {
      target: {
        latitude: MERCHANT_LAT,
        longitude: MERCHANT_LNG
      },
      zoom: 15
    },
    myLocationControlsEnabled: true,
    scaleControlsEnabled: true,
    zoomControlsEnabled: false,
    compassControlsEnabled: false
  };
  
  this.mapCallback = async (err: Error, mapController: map.MapComponentController) => {
    if (!err) {
      this.mapController = mapController;
      const merchantMarker: mapCommon.MarkerOptions = {
        position: { latitude: MERCHANT_LAT, longitude: MERCHANT_LNG },
        title: this.order.merchantName,
        anchorU: 0.5,
        anchorV: 1,
        clickable: true,
        iconBuilder: () => {
          this.MerchantIcon();
        }
      };
      await this.mapController.addMarker(merchantMarker);
      this.requestLocationPermission();
    }
  };
  ```
  页面通过[MapComponent（地图组件）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-mapcomponent)挂载地图。
  ```
  MapComponent({ mapOptions: this.mapOptions, mapCallback: this.mapCallback })
    .width('100%')
    .height(320)
    .borderRadius(12);
  ```
  商家与骑手标记均使用自定义iconBuilder绘制圆形图标加三角箭头效果；骑手位置更新时先移除旧标记再添加新标记。相机始终对准商家坐标并固定缩放级别，聚焦展示取餐点周边的街道环境。
  ```
  async updateRiderMarker(lat: number, lng: number): Promise<void> {
    if (!this.mapController) {
      return;
    }
    if (this.riderMarker) {
      this.riderMarker.remove();
    }
    const riderMarker: mapCommon.MarkerOptions = {
      position: { latitude: lat, longitude: lng },
      title: this.myLocationTitle,
      anchorU: 0.5,
      anchorV: 1,
      clickable: true,
      iconBuilder: () => {
        this.RiderIcon();
      }
    };
    this.riderMarker = await this.mapController.addMarker(riderMarker);
  }
  
  moveCameraToMerchant(): void {
    if (!this.mapController) {
      return;
    }
    const cameraPosition: mapCommon.CameraPosition = {
      target: { latitude: MERCHANT_LAT, longitude: MERCHANT_LNG },
      zoom: 15
    };
    const cameraUpdate = map.newCameraPosition(cameraPosition);
    this.mapController.moveCamera(cameraUpdate);
  }
  ```
5. 到店取餐距离校验
  基于Haversine公式按球面计算两个经纬度坐标间的距离。
  ```
  function haversineDistance(lat1: number, lng1: number, lat2: number, lng2: number): number {
    const R = 6371000;
    const dLat = (lat2 - lat1) * Math.PI / 180;
    const dLng = (lng2 - lng1) * Math.PI / 180;
    const a = Math.sin(dLat / 2) * Math.sin(dLat / 2) +
      Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
        Math.sin(dLng / 2) * Math.sin(dLng / 2);
    const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
    return R * c;
  }
  ```
  点击"到店取餐"按钮时校验骑手与商家间距离：100米以内提示取餐成功，否则提示尚未到店；定位未就绪时提示定位中。室内高精度定位保障商场内取餐校验的准确性。
  ```
  onPickUpClick(): void {
    if (!this.isLocationReady) {
      this.getUIContext().getPromptAction().showToast({ message: $r('app.string.toast_locating') });
      return;
    }
    const distance = haversineDistance(this.currentLat, this.currentLng, MERCHANT_LAT, MERCHANT_LNG);
    if (distance < 100) {
      this.getUIContext().getPromptAction().showToast({ message: $r('app.string.toast_pickup_success') });
    } else {
      this.getUIContext().getPromptAction().showToast({ message: $r('app.string.toast_not_at_shop') });
    }
  }
  ```
6. 一键拨号
  通过[call](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-call)的hasVoiceCapability检查设备拨号能力后，调用makeCall拉起系统拨号界面，快速联系商家或顾客。
  ```
  makePhoneCall(phoneNumber: string): void {
    if (call.hasVoiceCapability()) {
      call.makeCall(phoneNumber, (err: BusinessError) => {
        if (err) {
          console.error(`make call fail, err is: ${JSON.stringify(err)}`);
        }
      });
    }
  }
  ```
7. 周边服务设施搜索与展示
  首页标题栏点击"周边服务"，携带当前GCJ02与WGS84坐标跳转周边服务页面，未定位成功时降级使用商家坐标。
  ```
  goNearbyServices(): void {
    const params: NearbyPageParams = {
      lat: this.isLocationReady ? this.currentLat : MERCHANT_LAT,
      lng: this.isLocationReady ? this.currentLng : MERCHANT_LNG,
      wgsLat: this.isLocationReady ? this.wgsLat : MERCHANT_LAT,
      wgsLng: this.isLocationReady ? this.wgsLng : MERCHANT_LNG
    };
    this.getUIContext().getRouter().pushUrl({ url: 'pages/NearbyPage', params: params })
      .catch((err: BusinessError) => {
        console.error(`push nearby page fail, err is: ${JSON.stringify(err)}`);
      });
  }
  ```
  周边服务页面先通过逆地理编码getAddressesFromLocation解析当前位置的地址描述，在页面顶部展示；locale参数跟随应用当前语言传入（英文环境传en），地址描述与界面语言保持一致。
  ```
  getAddress(): void {
    const reqLat = this.wgsLat !== 0 ? this.wgsLat : this.lat;
    const reqLng = this.wgsLng !== 0 ? this.wgsLng : this.lng;
    try {
      const request: geoLocationManager.ReverseGeoCodeRequest = {
        latitude: reqLat,
        longitude: reqLng,
        locale: this.getAppLanguage(),
        maxItems: 1
      };
      geoLocationManager.getAddressesFromLocation(
        request,
        (err: BusinessError, addresses: Array<geoLocationManager.GeoAddress>) => {
          if (!err && addresses && addresses.length > 0) {
            const geo = addresses[0];
            let addr = geo.placeName ?? '';
            if (addr.length === 0) {
              addr = ((geo.locality ?? '') + (geo.subLocality ?? '') +
                (geo.roadName ?? '') + (geo.premises ?? ''));
            }
            if (addr.length > 0) {
              this.address = addr;
              if (this.webReady) {
                this.pushToWeb(`window.setAddress(${JSON.stringify(addr)})`, 'setAddress');
              }
            }
          }
        }
      );
    } catch (err) {
      console.error(`get address failed: ${JSON.stringify(err)}`);
    }
  }
  ```
  再按"换电站"、"卫生间"、"充电宝"三类关键字调用[site（地点搜索）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-site)的searchByText接口，搜索附近3公里内的POI并聚合名称、地址与距离信息；搜索关键字与language参数均跟随应用当前语言（中文下用中文关键字召回大陆POI，英文下用英文关键字），控制返回POI名称与地址的语种。
  ```
  async searchNearby(): Promise<void> {
    const location: mapCommon.LatLng = {
      latitude: this.lat,
      longitude: this.lng
    };
    const context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    const resourceManager = context.resourceManager;
    const categories: Array<NearbyCategory> = [
      { type: 'swap', query: resourceManager.getStringSync($r('app.string.nearby_query_swap').id) },
      { type: 'wc', query: resourceManager.getStringSync($r('app.string.nearby_query_wc').id) },
      { type: 'power', query: resourceManager.getStringSync($r('app.string.nearby_query_power').id) }
    ];
    const all: Array<NearbyPoi> = [];
    let failCount = 0;
    for (const category of categories) {
      try {
        const params: site.SearchByTextParams = {
          query: category.query,
          location: location,
          radius: 3000,
          language: this.getAppLanguage(),
          pageSize: 10,
          pageIndex: 1
        };
        const result: site.SearchByTextResult = await site.searchByText(params);
        const sites = result.sites ?? [];
        for (const item of sites) {
          const name = item.name ?? '';
          if (name.length === 0) {
            continue;
          }
          let distance = item.distance ?? -1;
          if (distance < 0 && item.location) {
            distance = haversineDistance(
              this.lat, this.lng, item.location.latitude, item.location.longitude);
          }
          const poi: NearbyPoi = {
            type: category.type,
            name: name,
            address: item.formatAddress ?? '',
            distance: distance
          };
          all.push(poi);
        }
      } catch (err) {
        failCount++;
        const e = err as BusinessError;
        console.error(`search nearby [${category.query}] failed, code: ${e.code}, message: ${e.message}`);
      }
    }
    this.searchDone = true;
    this.searchAllFailed = failCount === categories.length;
    this.poisJson = JSON.stringify(all);
    if (this.webReady) {
      this.pushPoisToWeb();
    }
  }
  ```
  周边列表使用[Web](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-web)组件加载本地网页rawfile/nearby.html渲染；onPageEnd回调后按序注入多语言文案、初始化坐标、当前地址与POI数据，网页界面文案跟随系统语言；系统语言变化后回到本页面时，onPageShow检测到语言变化会重新注入多语言文案，并按新语言重新发起地址解析与POI搜索。
  ```
  Web({ src: $rawfile('nearby.html'), controller: this.controller })
    .fileAccess(false)
    .geolocationAccess(false)
    .layoutWeight(1)
    .width('100%')
    .onPageEnd(() => {
      this.webReady = true;
      this.pushToWeb(`window.setI18n ? window.setI18n(${JSON.stringify(this.buildI18nJson())}) : 'setI18n-missing'`, 'setI18n');
      this.pushToWeb(`window.initNearby ? window.initNearby(${this.lat}, ${this.lng}) : 'initNearby-missing'`, 'initNearby');
      if (this.address.length > 0) {
        this.pushToWeb(`window.setAddress ? window.setAddress(${JSON.stringify(this.address)}) : 'setAddress-missing'`, 'setAddress');
      }
      if (this.searchDone) {
        this.pushPoisToWeb();
      }
    });
  ```

- 使用室内高精度定位服务前，需在HarmonyOS 开发者中心的"项目设置-开放能力管理"页面申请"室内高精度定位"能力，1~3个工作日审核通过后生效；仅支持商场、高铁站、机场和医院等场所，未开通时Location Kit仍支持室内网络定位，但精度较低。
- 使用地图展示与地点搜索能力前，需在HarmonyOS 开发者中心开通Map Kit服务并配置客户端ID，详情参见显示地图。
- 调试期间地图服务进程可能缓存旧的鉴权信息，导致地图加载失败并报错1002600003（App authentication failed），强制停止mapservice进程或重启设备后即可恢复。
- 用户拒绝过授权后系统不会再弹出权限申请弹窗，本示例通过requestPermissionOnSetting二次拉起授权设置弹窗引导用户开启定位权限。
- 周边服务网页nearby.html的界面文案由应用侧在onPageEnd回调中注入；系统语言切换后回到页面时通过onPageShow重新注入并重新搜索，无需退出页面。

#### 环境准备

- 本示例基于DevEco Studio 26.0.0 Release版本进行编译运行。
- 本示例基于API Version 26 Release版本进行开发与验证。
- 本示例基于HarmonyOS 7.0.0 Release版本进行开发。

#### 权限说明

- 获取模糊位置权限：ohos.permission.APPROXIMATELY_LOCATION。
- 获取精准位置权限：ohos.permission.LOCATION。
- 访问网络权限：ohos.permission.INTERNET。

#### 工程目录

```
├──entry/src/main/ets                     // 代码区
│  ├──entryability
│  │  └──EntryAbility.ets                 // 应用入口
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets           // 备份能力
│  ├──model
│  │  └──DeliveryOrder.ets                // 配送订单数据模型
│  └──pages
│     ├──Index.ets                        // 主页面
│     └──NearbyPage.ets                   // 周边服务页面
├──entry/src/main/resources               // 应用资源目录
│  ├──base/element/string.json            // 默认语言资源
│  ├──zh_CN/element/string.json           // 中文字符串资源
│  ├──en_US/element/string.json           // 英文字符串资源
│  └──rawfile
│     ├──nearby.html                      // 周边服务列表网页
│     ├──icon_charge.svg                  // 充电宝列表图标
│     └──icon_toilet.svg                  // 卫生间列表图标
└──screenshots
   └──IndoorPickupTracker.gif             // 效果预览图
```

#### 参考文档

[申请开放能力权限指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/location-apply-open-capability)

[申请位置权限开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/location-permission-guidelines)

[显示地图](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-presenting)

[@ohos.geoLocationManager（位置服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-geolocationmanager)

[@ohos.abilityAccessCtrl（程序访问控制管理）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-abilityaccessctrl)

[@ohos.telephony.call（拨打电话）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-call)

[MapComponent（地图组件）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-mapcomponent)

[mapCommon（地图属性模型）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common)

[site（地点搜索）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-site)

[Web](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-web)

[@ohos.web.webview（Webview）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-webview)

[定位结果在地图上显示时存在偏差](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-map-1)

#### 示例代码

[室内高精度定位骑手取餐追踪示例代码](https://gitcode.com/scenario_samples/IndoorPickupTracker)
