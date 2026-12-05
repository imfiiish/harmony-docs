---
title: "Obtaining Weather Data"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/weather-service-getweather
fileName: weather-service-getweather
lang: en
section: "Guides and API references > Guides > Application Services > Weather Service Kit"
updated: "2026-12-02 11:48:17"
---
# Obtaining Weather Data

Weather Service Kit can obtain weather data, such as real-time weather data and alert data, based on the longitude and latitude data you provide.

#### Constraints

This kit is supported on phones, tablets, and PCs/2-in-1 devices. Support for wearables is available starting from version 5.1.0(18), and for TVs starting from version 6.1.0(23).

#### (Optional) Obtaining Longitude and Latitude Information

To query the weather data of the current location, you need to [apply for required permissions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#applying-for-permissions) and obtain the latitude and longitude information of the current location. Specific steps are as follows:

1. Import the required modules.
  ```
  import { geoLocationManager } from '@kit.LocationKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call [getCurrentLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetcurrentlocation-2) to obtain the latitude and longitude information.
  ```
  return geoLocationManager.getCurrentLocation().then((result) => {
    hilog.info(DOMAIN, TAG, `current location latitude: ${result.latitude}, longitude: ${result.longitude}`);
    // ...
  }).catch((err: BusinessError) => {
    hilog.error(DOMAIN, TAG, `getCurrentLocation failed. Code: ${err.code}, message: ${err.message}`);
    // ...
  });
  ```

#### Querying Weather Data

After you provide the longitude and latitude data, Weather Service Kit returns the gridded weather data.

1. Import the required modules.
  ```
  import { weatherService } from '@kit.WeatherServiceKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Build a request object.
  - location: Use the data of the current location or the longitude and latitude of the place to be queried.
  - limitedDatasets: optional. Pass an array to request limited datasets. For details about the value range, please refer to weatherService.Dataset.
  ```
  let request: weatherService.WeatherRequest = {
    location: {
      latitude: this.latitude,
      longitude: this.longitude
    },
    limitedDatasets: [weatherService.Dataset.CURRENT, weatherService.Dataset.ALERTS]
  };
  ```
  If **limitedDatasets** is not set or is empty, all data supported by Weather Service Kit is returned by default. You can set **limitedDatasets** based on the weather data you need, so that the API request latency is greatly reduced.
3. Request data.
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
    this.errorMessage = `Failed to obtain the weather data: ${error.message}`;
    hilog.error(DOMAIN, TAG, `getWeather failed. Code: ${error.code}, message: ${error.message}`);
  }
  ```
  The use of the **getWeather** API depends on the context of the current ability. If you request weather data in an environment where the context cannot be obtained through the [getHostContext()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#gethostcontext12) API, for example, when running in a worker or task pool thread, you can call the [weatherService.getWeatherWithContext(context, request)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/weather-service-weatherservice#weatherservicegetweatherwithcontext) API to obtain the context of the ability.
