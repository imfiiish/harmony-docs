---
title: "地图定位显示与我的位置问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/map-kit-faq-0002
fileName: map-kit-faq-0002
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 地图服务（Map Kit） > 常见问题"
updated: "2026-11-25 08:18:37"
---
# 地图定位显示与我的位置问题排查

**Q：如何在地图上获取当前位置并显示？**

**A**：实现步骤如下：

1. 使用地图服务，必须使用手动签名，并在HarmonyOS 开发者中心平台配置开启地图服务，参考地图开发准备。
2. 打开设备状态栏，开启“位置功能”开关。
3. 使用定位功能，需要声明相关权限，可在module.json5中配置requestPermissions字段。申请如下权限：ohos.permission.APPROXIMATELY_LOCATION，ohos.permission.LOCATION，ohos.permission.LOCATION_IN_BACKGROUND。
4. 完成申请权限函数，用于向用户弹窗申请定位权限。主要实现原理为调用requestPermissionsFromUser接口。
  ```
  // 校验应用是否被授权定位权限，可以通过调用checkAccessToken()方法来校验当前是否已经授权。
    async checkPermission(): Promise<void> {
  
      let applyResult: boolean = false;
      const permissions: Array<Permissions> =
        ['ohos.permission.LOCATION', 'ohos.permission.APPROXIMATELY_LOCATION'];
      for (let permission of permissions) {
        let grantStatus: abilityAccessCtrl.GrantStatus = await this.checkAccessToken(permission);
        if (grantStatus === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED) {
          applyResult = true;
        } else {
          applyResult = false;
        }
      }
  
      if (!applyResult) {
        this.requestPermissions();
      } else {
        // 启用我的位置图层，mapController为地图操作类对象，获取方式详见地图呈现章节
        this.mapController?.setMyLocationEnabled(true);
        // 启用我的位置按钮
        this.mapController?.setMyLocationControlsEnabled(true);
      }
    }
  
    // 向用户申请授权
    requestPermissions(): void {
      let atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
      atManager.requestPermissionsFromUser(this.getUIContext().getHostContext() as common.UIAbilityContext,
        ['ohos.permission.LOCATION', 'ohos.permission.APPROXIMATELY_LOCATION', 'ohos.permission.INTERNET'])
        .then(() => {
          // 启用我的位置图层
          this.mapController?.setMyLocationEnabled(true);
          // 启用我的位置按钮
          this.mapController?.setMyLocationControlsEnabled(true);
          this.getMyLocation();
  
        })
        .catch((err: BusinessError) => {
          console.error(`Failed to request permissions from user. Code is ${err.code}, message is ${err.message}`);
        });
    }
  
    // 获取相应的权限
    async checkAccessToken(permission: Permissions): Promise<abilityAccessCtrl.GrantStatus> {
      let atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
      let grantStatus:
        abilityAccessCtrl.GrantStatus = abilityAccessCtrl.GrantStatus.PERMISSION_DENIED;
  
      // 获取应用程序的accessTokenID
      let tokenId: number = 0;
      try {
        let bundleInfo: bundleManager.BundleInfo =
          await bundleManager.getBundleInfoForSelf(bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION);
        let appInfo: bundleManager.ApplicationInfo = bundleInfo.appInfo;
        tokenId = appInfo.accessTokenId;
      } catch (error) {
        let err: BusinessError = error as BusinessError;
        console.error(`Failed to get bundle info for self. Code is ${err.code},message is ${err.message}`);
      }
  
      // 校验应用是否被授予权限
      try {
        grantStatus = await atManager.checkAccessToken(tokenId, permission);
      } catch (error) {
        let err: BusinessError = error as BusinessError;
        console.error(`Failed to check access token. Code is ${err.code}, message is ${err.message}`);
      }
      return grantStatus;
    }
  ```
5. 完成定位函数，主要用于获取当前的位置信息，并将当前的地图视图相机移动到该位置。主要实现原理是调用getCurrentLocation接口获取当前位置信息，调用setMyLocation接口将当前的地图视图相机移动过去。需要注意：getCurrentLocation接口获取的是WGS-84坐标系坐标，而地图显示的是GCJ02坐标系坐标，需要使用convertCoordinate接口进行一次转换。
  ```
  // 获取当前位置并视图移动过去
    getMyLocation() {
      // getCurrentLocation获取当前位置，使用Promise异步回调。
      geoLocationManager.getCurrentLocation()
        .then(async (result) => {
          console.info(`MapSignIn getMyLocation = ${JSON.stringify(result)}`);
          let position: geoLocationManager.Location = {
            'latitude': result.latitude,
            'longitude': result.longitude,
            'altitude': 0,
            'accuracy': 0,
            'speed': 0,
            'timeStamp': 0,
            'direction': 0,
            'timeSinceBoot': 0
          };
  
          // 在地图组件上设置“我的位置”坐标。
          this.mapController?.setMyLocation(position);
  
          // 创建CameraUpdate对象
          let gcj02Position: mapCommon.LatLng = await this.convertCoordinate(result.latitude, result.longitude);
          let latLng: mapCommon.LatLng = {
            latitude: gcj02Position.latitude,
            longitude: gcj02Position.longitude
          };
          let zoom = 17;
          let cameraUpdate = map.newLatLng(latLng, zoom);
  
          // 以动画方式移动地图相机
          this.mapController?.animateCamera(cameraUpdate, 1000);
        })
        .catch((error:BusinessError) => {
          console.error('promise, getCurrentLocation: error=' + JSON.stringify(error));
        });
    }
  
    // 将WGS84坐标转为GCJ02坐标
    async convertCoordinate(latitude: number, longitude: number): Promise<mapCommon.LatLng> {
      let wgs84Position: mapCommon.LatLng = {
        latitude: latitude,
        longitude: longitude
      };
  
      let gcj02Postion: mapCommon.LatLng =
        await map.convertCoordinate(mapCommon.CoordinateType.WGS84, mapCommon.CoordinateType.GCJ02, wgs84Position);
  
      return gcj02Postion;
    }
  ```
6. 完成以上函数后，最后使用MapComponent组件，生成一张新的地图。在aboutToAppear函数中向用户弹窗并获取定位授权。设置启用“我的位置”按钮，运行应用后点击按钮，即可进行我的位置定位。
  ```
  import { AsyncCallback, BusinessError } from '@kit.BasicServicesKit';
  import { abilityAccessCtrl, bundleManager, common, Permissions } from '@kit.AbilityKit';
  import { geoLocationManager } from '@kit.LocationKit';
  import { map, MapComponent, mapCommon } from '@kit.MapKit';
  
  @Entry
  @Component
  struct HuaweiMapDemo {
    // 定义参数mapOption,设置地图中心点坐标以及层级。
    private mapOption?: mapCommon.MapOptions;
    // 定义参数callback,通过callback回调的方式获取MapComponentController对象，用来操作地图。
    private callback?: AsyncCallback<map.MapComponentController>;
    // 定义地图参数mapController，获取地图的控制器类，用来操作地图
    private mapController?: map.MapComponentController;
  
    aboutToAppear(): void {
      this.checkPermission();
  
      // 地图初始化参数，设置地图中心坐标以及层级
      this.mapOption = {
        position: {
          target: {
            latitude: 39.9,
            longitude: 116.4
          },
          zoom: 10
        },
        myLocationControlsEnabled: true,
        scaleControlsEnabled: true,
      };
      // 地图初始化的回调
      this.callback = async (err, mapController) => {
        if (!err) {
  
          // 获取地图的控制器类，用来操作地图
          this.mapController = mapController;
          // 开启3d建筑图层
          let cameraUpdate = map.zoomTo(18);
          this.mapController?.moveCamera(cameraUpdate);
          this.mapController?.setBuildingEnabled(true);
  
          // 启用我的位置图层
          this.mapController?.setMyLocationEnabled(true);
          // 启用我的位置按钮
          this.mapController?.setMyLocationControlsEnabled(true);
  
          let style: mapCommon.MyLocationStyle = {
            anchorU: 0.5,
            anchorV: 0.5,
            radiusFillColor: 0xffff0000,
            // icon为自定义图标资源，使用时需要替换
            icon: $r('app.media.there'),
          };
          await this.mapController.setMyLocationStyle(style);
  
          // 初始化我的位置
          this.getMyLocation();
        }
      };
    }
  
    build() {
      Stack() {
  
        MapComponent({ mapOptions: this.mapOption, mapCallback: this.callback }).width('100%').height('100%');
      }.height('100%')
    }
  
    // 校验应用是否被授权定位权限，可以通过调用checkAccessToken()方法来校验当前是否已经授权。
    async checkPermission(): Promise<void> {
  
      let applyResult: boolean = false;
      const permissions: Array<Permissions> =
        ['ohos.permission.LOCATION', 'ohos.permission.APPROXIMATELY_LOCATION'];
      for (let permission of permissions) {
        let grantStatus: abilityAccessCtrl.GrantStatus = await this.checkAccessToken(permission);
        if (grantStatus === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED) {
          applyResult = true;
        } else {
          applyResult = false;
        }
      }
  
      if (!applyResult) {
        this.requestPermissions();
      } else {
        // 启用我的位置图层，mapController为地图操作类对象，获取方式详见地图呈现章节
        this.mapController?.setMyLocationEnabled(true);
        // 启用我的位置按钮
        this.mapController?.setMyLocationControlsEnabled(true);
      }
    }
  
    // 向用户申请授权
    requestPermissions(): void {
      let atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
      atManager.requestPermissionsFromUser(this.getUIContext().getHostContext() as common.UIAbilityContext,
        ['ohos.permission.LOCATION', 'ohos.permission.APPROXIMATELY_LOCATION', 'ohos.permission.INTERNET'])
        .then(() => {
          // 启用我的位置图层
          this.mapController?.setMyLocationEnabled(true);
          // 启用我的位置按钮
          this.mapController?.setMyLocationControlsEnabled(true);
          this.getMyLocation();
  
        })
        .catch((err: BusinessError) => {
          console.error(`Failed to request permissions from user. Code is ${err.code}, message is ${err.message}`);
        });
    }
  
    // 获取相应的权限
    async checkAccessToken(permission: Permissions): Promise<abilityAccessCtrl.GrantStatus> {
      let atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
      let grantStatus:
        abilityAccessCtrl.GrantStatus = abilityAccessCtrl.GrantStatus.PERMISSION_DENIED;
  
      // 获取应用程序的accessTokenID
      let tokenId: number = 0;
      try {
        let bundleInfo: bundleManager.BundleInfo =
          await bundleManager.getBundleInfoForSelf(bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION);
        let appInfo: bundleManager.ApplicationInfo = bundleInfo.appInfo;
        tokenId = appInfo.accessTokenId;
      } catch (error) {
        let err: BusinessError = error as BusinessError;
        console.error(`Failed to get bundle info for self. Code is ${err.code},message is ${err.message}`);
      }
  
      // 校验应用是否被授予权限
      try {
        grantStatus = await atManager.checkAccessToken(tokenId, permission);
      } catch (error) {
        let err: BusinessError = error as BusinessError;
        console.error(`Failed to check access token. Code is ${err.code}, message is ${err.message}`);
      }
      return grantStatus;
    }
    // 获取当前位置并视图移动过去
    getMyLocation() {
      // getCurrentLocation获取当前位置，使用Promise异步回调。
      geoLocationManager.getCurrentLocation()
        .then(async (result) => {
          console.info(`MapSignIn getMyLocation = ${JSON.stringify(result)}`);
          let position: geoLocationManager.Location = {
            'latitude': result.latitude,
            'longitude': result.longitude,
            'altitude': 0,
            'accuracy': 0,
            'speed': 0,
            'timeStamp': 0,
            'direction': 0,
            'timeSinceBoot': 0
          };
  
          // 在地图组件上设置“我的位置”坐标。
          this.mapController?.setMyLocation(position);
  
          // 创建CameraUpdate对象
          let gcj02Position: mapCommon.LatLng = await this.convertCoordinate(result.latitude, result.longitude);
          let latLng: mapCommon.LatLng = {
            latitude: gcj02Position.latitude,
            longitude: gcj02Position.longitude
          };
          let zoom = 17;
          let cameraUpdate = map.newLatLng(latLng, zoom);
  
          // 以动画方式移动地图相机
          this.mapController?.animateCamera(cameraUpdate, 1000);
        })
        .catch((error:BusinessError) => {
          console.error('promise, getCurrentLocation: error=' + JSON.stringify(error));
        });
    }
  
    // 将WGS84坐标转为GCJ02坐标
    async convertCoordinate(latitude: number, longitude: number): Promise<mapCommon.LatLng> {
      let wgs84Position: mapCommon.LatLng = {
        latitude: latitude,
        longitude: longitude
      };
  
      let gcj02Postion: mapCommon.LatLng =
        await map.convertCoordinate(mapCommon.CoordinateType.WGS84, mapCommon.CoordinateType.GCJ02, wgs84Position);
  
      return gcj02Postion;
    }
    }
  ```

**Q：地图白屏不显示。**

**A**：请参考官方文档[地图不显示](https://developer.huawei.com/consumer/cn/doc/harmonyos-faqs/map-faq-1)。

**Q：如何获取当前显示页面的中心点。**

**A**：可以使用[getCameraPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#getcameraposition)接口，返回的数据中target字段就是地图中心位置的经纬度坐标。

**Q：地图中我的位置功能失效如何排查？**

**A**：按照以下步骤进行排查：

- 确认是否获取到定位权限。
  1. 检查下module.json5里面是否申请ohos.permission.LOCATION和ohos.permission.APPROXIMATELY_LOCATION权限。
  2. 位置服务需要用户授权。
  3. 系统设置-应用和元服务-应用里检查是否有位置权限。
- 确认是否开启“我的位置”图层功能开关。使用setMyLocationEnabled接口，参数设置为true时启用“我的位置”图层。

**Q：如何用代码判断是否启动我的位置图层和我的位置按钮？**

**A**：使用[isMyLocationEnabled](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#ismylocationenabled)获取“我的位置”图层的开启状态，使用[isMyLocationControlsEnabled](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#ismylocationcontrolsenabled)获取“我的位置”按钮的启用状态。

**Q：Map Kit地图中，我的位置当前可以通过设置mapCommon.MyLocationDisplayType.FOLLOW_ROTATE，实现我的位置图标实时指向设备旋转方向。**

如何实现我的位置图标实时指向设备的移动方向，比如在跑步场景，我的位置实时指向跑步的方向？

**A**：前提条件：

- 需要申请"ohos.permission.LOCATION"和"ohos.permission.APPROXIMATELY_LOCATION"位置权限。
- 需要开通地图服务。

1. 设置我的位置图标自定义样式和移动效果，此方案场景，需设置displayType参数为mapCommon.MyLocationDisplayType.FOLLOW（我的位置图标不跟随或设备方向旋转）。
  ```
  let style: mapCommon.MyLocationStyle = {
    anchorU: 0.5,
    anchorV: 0.5,
    icon: $r('app.media.startIcon'), // 此处替换为自定义的我的位置图标
    displayType: mapCommon.MyLocationDisplayType.FOLLOW
  };
  await this.mapController.setMyLocationStyle(style);
  this.mapController.setMyLocationEnabled(true);
  ```
2. 通过geoLocationManager.on('locationChange')监听当前设备的位置信息Location，其中包括设备的移动方向信息（direction）。在监听回调中通过setMyLocation接口设置地图上我的位置图标的位置信息，其中包括显示我的位置图标方向为direction设备移动方向。
  ```
  let requestInfo: geoLocationManager.LocationRequest = {
    'priority': geoLocationManager.LocationRequestPriority.FIRST_FIX,
    'scenario': geoLocationManager.LocationRequestScenario.UNSET,
    'timeInterval': 1,
    'distanceInterval': 0,
    'maxAccuracy': 0
  };
  let locationChange = (location: geoLocationManager.Location): void => {
    location.accuracy = 0;
    this.mapController?.setMyLocation(location);
  };
  try {
    geoLocationManager.on('locationChange', requestInfo, locationChange);
  } catch (err) {
    console.error("errCode:" + err.code + ", message:" + err.message);
  }
  ```

direction设备移动方向只有在使用GPS定位时才返回有效值，请在空旷的室外进行测试验证。

完整代码：

```
import { mapCommon, MapComponent, map } from '@kit.MapKit';
import { AsyncCallback } from '@kit.BasicServicesKit';
import { geoLocationManager } from '@kit.LocationKit';

@Entry
@Component
struct MyLocationDirection {
  private mapOptions?: mapCommon.MapOptions;
  private callback?: AsyncCallback<map.MapComponentController>;
  private mapController?: map.MapComponentController;

  aboutToAppear(): void {
    // 地图初始化参数，设置地图中心点坐标及层级
    this.mapOptions = {
      position: {
        target: {
          latitude: 39.9,
          longitude: 116.4
        },
        zoom: 10
      }
    };

    // 地图初始化的回调
    this.callback = async (err, mapController) => {
      if (!err) {
        // 获取地图的控制器类，用来操作地图
        this.mapController = mapController;
        let style: mapCommon.MyLocationStyle = {
          anchorU: 0.5,
          anchorV: 0.5,
          icon: $r('app.media.startIcon'), // 此处替换为自定义的我的位置图标
          displayType: mapCommon.MyLocationDisplayType.FOLLOW
        };
        await this.mapController.setMyLocationStyle(style);
        this.mapController.setMyLocationEnabled(true);

        let requestInfo: geoLocationManager.LocationRequest = {
          'priority': geoLocationManager.LocationRequestPriority.FIRST_FIX,
          'scenario': geoLocationManager.LocationRequestScenario.UNSET,
          'timeInterval': 1,
          'distanceInterval': 0,
          'maxAccuracy': 0
        };
        let locationChange = (location: geoLocationManager.Location): void => {
          location.accuracy = 0;
          this.mapController?.setMyLocation(location);
        };
        try {
          geoLocationManager.on('locationChange', requestInfo, locationChange);
        } catch (err) {
          console.error("errCode:" + err.code + ", message:" + err.message);
        }
      }
    };
  }

  build() {
    Stack() {
      // 调用MapComponent组件初始化地图
      MapComponent({
        mapOptions: this.mapOptions,
        mapCallback: this.callback,
      })
        .width('100%')
        .height('100%');
    }.height('100%')
  }
}
```
