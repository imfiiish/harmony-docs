---
title: "获取天气数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/weather-service-getweather
fileName: weather-service-getweather
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Weather Service Kit（天气服务）"
updated: "2026-11-30 07:06:40"
---
# 获取天气数据

通过开发者提供的经纬度数据，获取天气数据，比如：实况数据、预警数据。

#### 约束与限制

本kit支持Phone、Tablet、PC/2in1设备，并且从5.1.0(18)版本开始，新增支持Wearable设备，从6.1.0(23)版本开始，新增支持TV设备。

#### （可选）获取当前位置经纬度

当开发者需要查询当前位置的天气数据时，需要先[申请权限](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-geolocationmanager#申请权限)，并且获取当前位置的经纬度信息。获取当前位置的经纬度信息方法如下：

1. 导入模块。
  ```
  import { geoLocationManager } from '@kit.LocationKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 调用[getCurrentLocation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetcurrentlocation-2)，获取经纬度。
  ```
  return geoLocationManager.getCurrentLocation().then((result) => {
    hilog.info(DOMAIN, TAG, `current location latitude: ${result.latitude}, longitude: ${result.longitude}`);
    // ...
  }).catch((err: BusinessError) => {
    hilog.error(DOMAIN, TAG, `getCurrentLocation failed. Code: ${err.code}, message: ${err.message}`);
    // ...
  });
  ```

#### 查询天气数据

Weather Service Kit依赖开发者提供的经纬度数据，返回格点天气数据。

1. 导入模块。
  ```
  import { weatherService } from '@kit.WeatherServiceKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 创建请求对象。
  - location：使用当前位置的数据，或者填入查询目的地的经纬度。
  - limitedDatasets：为可选字段，传入一个数组，表示请求有限的数据集，取值范围参考weatherService.Dataset。
  ```
  let request: weatherService.WeatherRequest = {
    location: {
      latitude: this.latitude,
      longitude: this.longitude
    },
    limitedDatasets: [weatherService.Dataset.CURRENT, weatherService.Dataset.ALERTS]
  };
  ```
  如果limitedDatasets参数不传值，或者传入的数组为空，则默认返回Weather Service Kit支持的所有数据。根据实际需要的天气数据设置limitedDatasets，可以大幅降低接口请求时延。
3. 请求数据。
  ```
  try {
    let weather: weatherService.Weather = await weatherService.getWeather(request);
    if (weather.current) {
      hilog.info(DOMAIN, TAG, `getWeather current temperature: ${weather.current.temperature}`);
    }
    if (weather.alerts?.length) {
      hilog.info(DOMAIN, TAG, `getWeather alert: ${weather.alerts[0].title}`);
    }
    this.weather = weather;
  } catch (err) {
    let error = err as BusinessError;
    this.errorMessage = `获取天气失败: ${error.message}`;
    hilog.error(DOMAIN, TAG, `getWeather failed. Code: ${error.code}, message: ${error.message}`);
  }
  ```
  getWeather接口的使用依赖当前Ability的Context，如果开发者在无法通过[getHostContext()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#gethostcontext12)接口获取到Context的环境中请求天气数据，例如使用worker或者taskpool的子线程场景，请使用[weatherService.getWeatherWithContext(context, request)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/weather-service-weatherservice#weatherservicegetweatherwithcontext)方法并提供Ability的Context信息。
