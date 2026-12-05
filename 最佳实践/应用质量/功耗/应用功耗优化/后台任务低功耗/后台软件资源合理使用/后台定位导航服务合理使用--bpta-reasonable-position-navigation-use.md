---
title: "后台定位导航服务合理使用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-reasonable-position-navigation-use
fileName: bpta-reasonable-position-navigation-use
lang: cn
section: "最佳实践 > 应用质量 > 功耗 > 应用功耗优化 > 后台任务低功耗 > 后台软件资源合理使用"
updated: "2026-11-30 08:03:24"
---
# 后台定位导航服务合理使用

使用定位导航服务时，申请长时任务的应用需设置正确应用场景。

#### 约束

不涉及

#### 示例

应用可以使用被动定位：

方式1：

```
import { geoLocationManager } from '@kit.LocationKit';

let requestInfo: geoLocationManager.LocationRequest = {
  'scenario': geoLocationManager.LocationRequestScenario.NO_POWER,
  'timeInterval': 0,
  'distanceInterval': 0,
  'maxAccuracy': 0
};
```

方式2：

```
import { geoLocationManager } from '@kit.LocationKit';

let requestInfo: geoLocationManager.LocationRequest = {
  'priority': geoLocationManager.LocationRequestPriority.LOW_POWER,
  'timeInterval': 0,
  'distanceInterval': 0,
  'maxAccuracy': 0
};
```

有关定位服务开发相关接口的使用，详情可以参考[Location Kit（位置服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/location-kit)。
