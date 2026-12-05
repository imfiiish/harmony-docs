---
title: "weatherService (Weather Data Service)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/weather-service-weatherservice
fileName: weather-service-weatherservice
lang: en
section: "Guides and API references > API references > Application Services > Weather Service Kit > ArkTS APIs"
updated: "2026-12-02 11:54:55"
---
# weatherService (Weather Data Service)

This module provides the weather data service.

**Since:** 5.0.0(12)

#### Modules to Import

```
import { weatherService } from '@kit.WeatherServiceKit';
```

#### weatherService.getWeather

getWeather(request: WeatherRequest): Promise<Weather>

Obtains weather data. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| request | [WeatherRequest](#weatherrequest) | Yes | Weather data request body. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[Weather](#weather)> | Promise used to return the weather data object. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/weather-service-error-code).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1011900001 | Capability is not configured. |
| 1011900002 | The requested longitude and latitude grid point lacks data. |
| 1011900003 | Network error. |
| 1011900004 | System error. |

**Example:**

```
// Import required modules.
import { weatherService } from '@kit.WeatherServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

async function getWeatherData() {
  // Initialize parameters.
  let request: weatherService.WeatherRequest = {
    location: {
      latitude: 22.62,
      longitude: 114.07
    },
    // Specify the data you need to request. If this parameter is not set, all data supported will be returned by default.
    limitedDatasets: [weatherService.Dataset.CURRENT, weatherService.Dataset.ALERTS]
  }

  // Request and error handling.
  try {
    let weather = await weatherService.getWeather(request);
    if (weather.current) {
      console.info('getWeather current temperature: ' + weather.current.temperature);
    }
    if (weather.alerts?.length) {
      console.info('getWeather alert: ' + weather.alerts[0].title);
    }
  } catch (err) {
    err = err as BusinessError;
    console.error(`getWeather failed. Code: ${err.code}, message: ${err.message}`);
  }
}
```

#### weatherService.getWeatherWithContext

getWeatherWithContext(context: common.Context, request: WeatherRequest): Promise<Weather>

Obtains weather data based on the context provided by the caller. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.2(14).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.2(14)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context) | Yes | Context. Currently, only the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) or [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability) context is supported. |
| request | [WeatherRequest](#weatherrequest) | Yes | Weather data request body. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[Weather](#weather)> | Promise used to return the weather data object. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/weather-service-error-code).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1011900001 | Capability is not configured. |
| 1011900002 | The requested longitude and latitude grid point lacks data. |
| 1011900003 | Network error. |
| 1011900004 | System error. |

**Example:**

```
// Import required modules.
import { UIAbility, common } from '@kit.AbilityKit';
import { weatherService } from '@kit.WeatherServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { taskpool } from '@kit.ArkTS';

@Concurrent
async function getWeatherData(context: common.Context) {
  let request: weatherService.WeatherRequest = {
    location: {
      latitude: 22.62,
      longitude: 114.07
    },
    // Specify the data you need to request. If this parameter is not set, all data supported will be returned by default.
    limitedDatasets: [weatherService.Dataset.CURRENT, weatherService.Dataset.ALERTS]
  }

  // Request and error handling.
  try {
    let weather = await weatherService.getWeatherWithContext(context, request);
    if (weather.current) {
      console.info('getWeatherWithContext current temperature: ' + weather.current.temperature);
    }
    if (weather.alerts?.length) {
      console.info('getWeatherWithContext alert: ' + weather.alerts[0].title);
    }
  } catch (err) {
    err = err as BusinessError;
    console.error(`getWeatherWithContext failed. Code: ${err.code}, message: ${err.message}`);
  }
}

async function executeGetWeather(context: common.Context): Promise<void> {
  try {
    const task: taskpool.Task = new taskpool.Task(getWeatherData, context);
    await taskpool.execute(task);
  } catch (err) {
    err = err as BusinessError;
    console.error(`executeGetWeather failed. Code: ${err.code}, message: ${err.message}`);
  }
}

export default class EntryAbility extends UIAbility {
  onCreate(): void {
    executeGetWeather(this.context);
  }
}
```

#### WeatherRequest

Weather data request class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| location | [Location](#location) | No | No | Location information. |
| limitedDatasets | [Dataset](#dataset)[] | No | Yes | Data type array. Only the data of the specified types is returned. If this parameter is not set or the array is empty, all data supported is returned by default. |

#### Location

Location information.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| latitude | number | No | No | Latitude. Value range: [-90, 90]. In versions earlier than 6.1.0(23), the value can contain two decimal places. Since version 6.1.0(23), the value can contain five decimal places in the Chinese mainland, and two decimal places in other regions. |
| longitude | number | No | No | Longitude. Value range: [-180, 180]. In versions earlier than 6.1.0(23), the value can contain two decimal places. Since version 6.1.0(23), the value can contain five decimal places in the Chinese mainland, and two decimal places in other regions. |

#### Weather

Weather data class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| current | [CurrentWeather](#currentweather) | No | Yes | Real-time weather. If **limitedDatasets** is set and the array does not contain [Dataset](#dataset).CURRENT, this field is not returned. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| daily | [Forecast](#forecastt)<[DailyWeather](#dailyweather)> | No | Yes | Multi-day weather forecasts. If **limitedDatasets** is set and the array does not contain [Dataset](#dataset).DAILY, this field is not returned. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| hourly | [Forecast](#forecastt)<[HourlyWeather](#hourlyweather)> | No | Yes | Hourly weather forecasts. If **limitedDatasets** is set and the array does not contain [Dataset](#dataset).HOURLY, this field is not returned. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| minute | [Forecast](#forecastt)<[MinuteWeather](#minuteweather)> | No | Yes | Minutely precipitation forecasts. If **limitedDatasets** is set and the array does not contain [Dataset](#dataset).MINUTE, or there is no precipitation in the area in the short term, this field is not returned. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| alerts | [WeatherAlert](#weatheralert)[] | No | Yes | Weather alert. If **limitedDatasets** is set and the array does not contain [Dataset](#dataset).ALERTS, or there is no alert for the area currently, this field is not returned. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| indices | [WeatherIndex](#weatherindex)[] | No | Yes | Weather index. If **limitedDatasets** is set and the array does not contain [Dataset](#dataset).INDICES, this field is not returned. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| tides | [Tide](#tide)[] | No | Yes | Tide. If **limitedDatasets** is set and the array does not contain [Dataset](#dataset).TIDES, or there is no tide station in the area, this field is not returned. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| city | [City](#city) | No | Yes | City information corresponding to the requested longitude and latitude. If **limitedDatasets** is set and the array does not contain [Dataset](#dataset).CITY, this field is not returned. **Atomic service API:** This API can be used in atomic services since API version 6.1.0(23). **Since:** 6.1.0(23) |
| glow | [Forecast](#forecastt)<[GlowDayWeather](#glowdayweather)> | No | Yes | Sunrise glow and sunset glow forecasts. If **limitedDatasets** is set and the array does not contain [Dataset](#dataset).GLOW, this field is not returned. **Atomic service API:** This API can be used in atomic services since API version 26.0.1. **Since:** 26.0.1 |
| metadata | [WeatherMetadata](#weathermetadata) | No | No | Weather metadata. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| attributions | [WeatherAttribution](#weatherattribution)[] | No | No | Attribution of weather data. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |

#### CurrentWeather

Real-time weather data class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| temperature | number | No | No | Temperature. Unit: °C **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| apparentTemperature | number | No | No | Apparent temperature. Unit: °C **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| humidity | number | No | No | Relative humidity. For example, if the humidity is 30%, the value **30** is returned. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| pressure | number | No | No | Surface pressure. Unit: hPa **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| pressureTrend | [PressureTrend](#pressuretrend) | No | No | Pressure tendency. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| wind | [Wind](#wind) | No | No | Wind strength and direction. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| cloudCover | number | No | No | Cloud cover. For example, if the cloud cover is 30%, the value **30** is returned. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| condition | [WeatherCondition](#weathercondition) | No | No | Weather phenomenon. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| uvIndex | [UVIndex](#uvindex) | No | No | UV index. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| aqi | [WeatherAqi](#weatheraqi) | No | Yes | Air quality. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| visibility | number | No | No | Visibility. Unit: km **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| updateTime | Date | No | No | Data update time in UTC. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| expirationTime | Date | No | No | Data expiration time in UTC. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| summary | string | No | Yes | Brief description of the real-time weather. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| alertTitle | string | No | Yes | Alert title. **Atomic service API:** This API can be used in atomic services since API version 6.1.0(23). **Since:** 6.1.0(23) |

#### Forecast<T>

Set of weather forecast data.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| forecast | T[] | No | No | Forecast data set. |
| updateTime | Date | No | No | Data update time in UTC. |
| expirationTime | Date | No | No | Data expiration time in UTC. |
| summary | string | No | Yes | Brief description of the forecast data. This field is returned only for minutely precipitation forecast. |

#### DailyWeather

Multi-day weather data class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| date | Date | No | No | Date of each day in UTC. |
| highTemperature | number | No | No | High temperature. Unit: °C |
| lowTemperature | number | No | No | Low temperature. Unit: °C |
| highApparentTemperature | number | No | No | High apparent temperature. Unit: °C |
| lowApparentTemperature | number | No | No | Low apparent temperature. Unit: °C |
| uvIndex | [UVIndex](#uvindex) | No | No | UV index. |
| aqi | [WeatherAqi](#weatheraqi) | No | Yes | Air quality. |
| visibility | number | No | No | Visibility. Unit: km |
| moon | [MoonEvents](#moonevents) | No | No | Information such as moonrise/moonset time and moon phase. |
| sun | [SunEvents](#sunevents) | No | No | Sunrise/Sunset time. |
| daytimeForecast | [DayPartForecast](#daypartforecast) | No | No | Daytime weather data. |
| overnightForecast | [DayPartForecast](#daypartforecast) | No | No | Nighttime weather data. |
| pressure | number | No | No | Surface pressure. Unit: hPa |

#### HourlyWeather

Hourly weather data class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| date | Date | No | No | Date in UTC, accurate to hour. |
| temperature | number | No | No | Temperature. Unit: °C |
| apparentTemperature | number | No | No | Apparent temperature. Unit: °C |
| humidity | number | No | No | Relative humidity. For example, if the humidity is 30%, the value **30** is returned. |
| wind | [Wind](#wind) | No | No | Wind strength and direction. |
| cloudCover | number | No | No | Cloud cover. For example, if the cloud cover is 30%, the value **30** is returned. |
| condition | [WeatherCondition](#weathercondition) | No | No | Weather phenomenon. |
| uvIndex | [UVIndex](#uvindex) | No | No | UV index. |
| aqi | [WeatherAqi](#weatheraqi) | No | Yes | Air quality. |
| visibility | number | No | No | Visibility. Unit: km |
| precipitationProbability | number | No | No | Precipitation probability. |
| precipitationAmount | number | No | No | Amount of precipitation. Unit: mm |

#### MinuteWeather

Minutely precipitation data class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| date | Date | No | No | Date in UTC, accurate to minute. |
| precipitation | [Precipitation](#precipitation) | No | No | Precipitation type. |
| precipitationIntensity | number | No | No | Precipitation density. Value range: [0, 1]. |

#### WeatherAlert

Weather alert class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| updateTime | Date | No | No | Data update time in UTC. |
| expirationTime | Date | No | No | Data expiration time in UTC. |
| id | string | No | No | Alert ID. |
| title | string | No | No | Alert title. |
| region | string | No | Yes | Alert area. |
| level | [AlertLevel](#alertlevel) | No | No | Alert level. |
| levelDescription | string | No | No | Alert level description. |
| type | [AlertType](#alerttype) | No | No | Alert type. |
| typeDescription | string | No | No | Alert type description. |
| content | string | No | No | Main body of the alert. |
| guide | string | No | Yes | Safety guide for the alert. |
| detailsUrl | string | No | Yes | Link to the alert details. |
| source | string | No | No | Alert source. |
| icon | [resourceManager.Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#resource9) | No | Yes | Alert icon. |

#### WeatherIndex

Weather index data class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| updateTime | Date | No | No | Data update time in UTC. |
| expirationTime | Date | No | No | Data expiration time in UTC. |
| type | [WeatherIndexType](#weatherindextype) | No | No | Index type. |
| name | string | No | No | Index name. |
| dailyItems | [DailyIndex](#dailyindex)[] | No | No | Daily index details. |

#### Tide

Tide data class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| updateTime | Date | No | No | Data update time in UTC. |
| expirationTime | Date | No | No | Data expiration time in UTC. |
| stationId | string | No | No | Tide station ID. |
| stationName | string | No | No | Tide station name. |
| hourlyTides | [HourlyTide](#hourlytide)[] | No | No | Hourly tide data. |

#### City

City information class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 6.1.0(23).

**System capability:** SystemCapability.Weather.Core

**Since:** 6.1.0(23)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| countryCode | string | No | No | Two-digit country code defined in the ISO 3166-1 standard. |
| level | number | No | No | Administrative division level. **0**: country **1**: province **2**: prefecture-level city **3**: county/district |
| localizedName | string | No | No | City name in the local language. |
| chineseName | string | No | Yes | City name in Chinese. |
| englishName | string | No | Yes | City name in English. |
| timezone | string | No | Yes | Time zone. |
| administrativeAreas | [AdministrativeArea](#administrativearea)[] | No | Yes | List of administrative area information. |

#### GlowDayWeather

Class of the daily sunrise glow and sunset glow data.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability:** SystemCapability.Weather.Core

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| date | Date | No | No | Date of the sunrise glow and sunset glow, in UTC. |
| sunriseGlow | [GlowInfo](#glowinfo) | No | Yes | Sunrise glow information, including the start time, end time, and occurrence probability. |
| sunsetGlow | [GlowInfo](#glowinfo) | No | Yes | Sunset glow information, including the start time, end time, and occurrence probability. |

#### WeatherMetadata

Weather metadata class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| requestTime | Date | No | No | API request time in UTC. |
| version | string | No | No | Weather Service Kit version. |
| timeZone | string | No | Yes | Time zone of the location to be queried. |

#### WeatherAttribution

Weather data attribution class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| serviceName | string | No | No | Name of a data provider. |
| legalPageUrl | string | No | No | Attribution page URL. |

#### Wind

Class of wind strength and direction data.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| direction | [CompassDirection](#compassdirection) | No | No | Wind direction. |
| speed | number | No | No | Wind speed. Unit: km/h |
| level | number | No | No | Wind scale. |
| gustDirection | [CompassDirection](#compassdirection) | No | Yes | Wind gust direction. |
| gustSpeed | number | No | Yes | Wind gust speed. Unit: km/h |
| gustLevel | number | No | Yes | Wind gust scale. |

#### WeatherCondition

Weather phenomenon data class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [ConditionType](#conditiontype) | No | No | Type of the weather phenomenon. |
| icon | [resourceManager.Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#resource9) | No | No | Icon of the weather phenomenon. |
| description | string | No | No | Description of the weather phenomenon. |

#### UVIndex

UV index data class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| category | [ExposureCategory](#exposurecategory) | No | No | UV exposure category. |
| value | number | No | No | UV level. |
| description | string | No | No | UV level description. |

#### WeatherAqi

Air quality data class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| no2 | number | No | Yes | NO2 concentration. Unit: μg/m3 |
| o3 | number | No | Yes | Ozone concentration. Unit: μg/m3 |
| pm10 | number | No | Yes | PM10 concentration. Unit: μg/m3 |
| pm25 | number | No | Yes | PM2.5 concentration. Unit: μg/m3 |
| so2 | number | No | Yes | SO2 concentration. Unit: μg/m3 |
| co | number | No | Yes | CO concentration. Unit: μg/m3 |
| aqiValue | number | No | No | Numeric value of air quality. |
| aqiCategory | [AqiCategory](#aqicategory) | No | No | Air quality category. |
| aqiDescription | string | No | No | Air quality category description. |

#### MoonEvents

Class of information such as moonrise/moonset time and moon phase.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| moonrise | Date | No | No | Moonrise time in UTC. |
| moonset | Date | No | No | Moonset time in UTC. |
| phase | [MoonPhase](#moonphase) | No | No | Moon phase. |
| illuminatedFraction | number | No | Yes | Percent of the moon illuminated. For example, if the percent is 30%, the value **30** is returned. |
| age | number | No | Yes | Moon's age. |

#### MoonPhase

Moon phase information class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [MoonPhaseType](#moonphasetype) | No | No | Type of the moon phase. |
| description | string | No | No | Description of the moon phase. |
| icon | [resourceManager.Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#resource9) | No | No | Moon phase icon. |

#### SunEvents

Sunrise/Sunset information class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| sunrise | Date | No | No | Sunrise time in UTC. |
| sunset | Date | No | No | Sunset time in UTC. |

#### DayPartForecast

Class of weather information in certain time segments of a day.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| wind | [Wind](#wind) | No | No | Wind strength and direction. |
| humidity | number | No | No | Relative humidity. For example, if the humidity is 30%, the value **30** is returned. |
| cloudCover | number | No | No | Cloud cover. For example, if the cloud cover is 30%, the value **30** is returned. |
| condition | [WeatherCondition](#weathercondition) | No | No | Weather phenomenon. |
| precipitationProbability | number | No | No | Precipitation probability. |
| precipitationAmount | number | No | No | Amount of precipitation. Unit: mm |
| rainfallProbability | number | No | Yes | Rainfall probability. |
| rainfallAmount | number | No | Yes | Rainfall amount. Unit: mm |
| snowfallProbability | number | No | Yes | Snowfall probability. |
| snowfallAmount | number | No | Yes | Snowfall amount. Unit: mm |

#### DailyIndex

Class of daily weather index data.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| date | Date | No | No | Date of each day in UTC. |
| level | number | No | No | Index level. |
| levelDescription | string | No | No | Index level description. |
| content | string | No | No | Index content. |

#### HourlyTide

Hourly tide data class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| date | Date | No | No | Date in UTC, accurate to hour. |
| category | [TideCategory](#tidecategory) | No | Yes | Tide type. |
| height | number | No | No | Tidal height. Unit: cm |

#### GlowInfo

Class of the sunrise glow and sunset glow information.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability:** SystemCapability.Weather.Core

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| start | Date | No | No | Start time of the sunrise glow or sunset glow, in UTC. |
| end | Date | No | No | End time of the sunrise glow or sunset glow, in UTC. |
| probability | number | No | Yes | Occurrence probability of the sunrise glow or sunset glow. The value range is [0, 100]. |
| qualityLevel | number | No | Yes | Quality level of the sunrise glow or sunset glow. The value range is [1, 4]. **1**: poor **2**: fair **3**: good **4**: excellent |
| qualityProbability | number | No | Yes | Percentage value representing the sunrise glow or sunset glow quality. The value range is [0, 100]. |

#### AdministrativeArea

Administrative area information class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 6.1.0(23).

**System capability:** SystemCapability.Weather.Core

**Since:** 6.1.0(23)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| level | number | No | No | Administrative division level. **0**: country **1**: province **2**: prefecture-level city **3**: county/district |
| localizedName | string | No | No | Name in the local language. |
| chineseName | string | No | Yes | Name in Chinese. |
| englishName | string | No | Yes | Name in English. |

#### Dataset

Enumerates datasets.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| CURRENT | 0 | Real-time weather. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| DAILY | 1 | Multi-day weather forecasts. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| HOURLY | 2 | Hourly weather forecasts. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| MINUTE | 3 | Minutely precipitation forecasts. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| ALERTS | 4 | Weather alert. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| INDICES | 5 | Weather index. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| TIDES | 6 | Tide. **Atomic service API:** This API can be used in atomic services since API version 5.0.0(12). |
| CITY | 7 | City information. **Atomic service API:** This API can be used in atomic services since API version 6.1.0(23). **Since:** 6.1.0(23) |
| GLOW | 8 | Sunrise glow and sunset glow forecasts. **Atomic service API:** This API can be used in atomic services since API version 26.0.1. **Since:** 26.0.1 |

#### PressureTrend

Enumerates the types of pressure tendency.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| UNDEFINED | 0 | Undefined type. |
| FALLING | 1 | Falling. |
| RISING | 2 | Rising. |
| STEADY | 3 | Stable. |

#### ConditionType

Enumerates weather phenomenon types.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| UNDEFINED | 0 | Undefined type. |
| SUNNY | 1 | Sunny. |
| MOSTLY_SUNNY | 2 | Cloudy. |
| PARTLY_SUNNY | 3 | Cloudy. |
| INTERMITTENT_CLOUDS | 4 | Cloudy. |
| HAZY_SUNSHINE | 5 | Haze. |
| MOSTLY_CLOUDY | 6 | Cloudy. |
| CLOUDY | 7 | Cloudy. |
| OVERCAST | 8 | Overcast. |
| FOG | 11 | Fog. |
| SHOWERS | 12 | Showers. |
| MOSTLY_CLOUDY_WITH_SHOWERS | 13 | Showers. |
| PARTLY_SUNNY_WITH_SHOWERS | 14 | Showers. |
| T_STORMS | 15 | Thundershower. |
| MOSTLY_CLOUDY_WITH_T_STORMS | 16 | Thundershower. |
| PARTLY_SUNNY_WITH_T_STORMS | 17 | Thundershower. |
| RAIN | 18 | Rain. |
| FLURRIES | 19 | Flurries. |
| MOSTLY_CLOUDY_WITH_FLURRIES | 20 | Flurries. |
| PARTLY_SUNNY_WITH_FLURRIES | 21 | Flurries. |
| SNOW | 22 | Snow. |
| MOSTLY_CLOUDY_WITH_SNOW | 23 | Snow. |
| ICE | 24 | Snow. |
| SLEET | 25 | Sleet. |
| FREEZING_RAIN | 26 | Rain. |
| RAIN_AND_SNOW | 29 | Sleet. |
| HOT | 30 | Hot. |
| COLD | 31 | Cold. |
| WINDY | 32 | Windy. |
| CLEAR | 33 | Sunny. |
| MOSTLY_CLEAR | 34 | Cloudy. |
| PARTLY_CLOUDY | 35 | Cloudy. |
| INTERMITTENT_CLOUDS_NIGHT | 36 | Cloudy. |
| HAZY_MOONLIGHT | 37 | Haze. |
| MOSTLY_CLOUDY_NIGHT | 38 | Cloudy. |
| PARTLY_CLOUDY_WITH_SHOWERS | 39 | Showers. |
| MOSTLY_CLOUDY_WITH_SHOWERS_NIGHT | 40 | Showers. |
| PARTLY_CLOUDY_WITH_T_STORMS | 41 | Thundershower. |
| MOSTLY_CLOUDY_WITH_T_STORMS_NIGHT | 42 | Thundershower. |
| MOSTLY_CLOUDY_WITH_FLURRIES_NIGHT | 43 | Flurries. |
| MOSTLY_CLOUDY_WITH_SNOW_NIGHT | 44 | Snow. |
| THUNDERSHOWER_WITH_HAIL | 45 | Hail. |
| LIGHT_RAIN | 46 | Light rain. |
| MODERATE_RAIN | 47 | Moderate rain. |
| HEAVY_RAIN | 48 | Heavy rain. |
| STORM | 49 | Rainstorm. |
| HEAVY_STORM | 50 | Rainstorm. |
| SEVERE_STORM | 51 | Severe rainstorm. |
| LIGHT_SNOW | 52 | Flurries. |
| MODERATE_SNOW | 53 | Moderate snow. |
| HEAVY_SNOW | 54 | Heavy snow. |
| SNOWSTORM | 55 | Snowstorm. |
| DUST_STORM | 56 | Dust storm. |
| LIGHT_TO_MODERATE_RAIN | 57 | Moderate rain. |
| MODERATE_TO_HEAVY_RAIN | 58 | Heavy rain. |
| HEAVY_RAIN_TO_STORM | 59 | Rainstorm. |
| STORM_TO_HEAVY_STORM | 60 | Rainstorm. |
| HEAVY_TO_SEVERE_STORM | 61 | Severe rainstorm. |
| LIGHT_TO_MODERATE_SNOW | 62 | Moderate snow. |
| MODERATE_TO_HEAVY_SNOW | 63 | Heavy snow. |
| HEAVY_SNOW_TO_SNOWSTORM | 64 | Snowstorm. |
| DUST | 65 | Suspended dust. |
| SAND | 66 | Blowing sand. |
| SANDSTORM | 67 | Sandstorm. |
| DENSE_FOGGY | 68 | Fog. |
| MODERATE_FOGGY | 69 | Fog. |
| MODERATE_HAZE | 70 | Haze. |
| HEAVY_HAZE | 71 | Haze. |
| SEVERE_HAZE | 72 | Haze. |
| HEAVY_FOGGY | 73 | Fog. |
| SEVERE_FOGGY | 74 | Fog. |
| OVERCAST_NIGHT | 75 | Overcast. |
| BLOWING_SNOW | 76 | Flurries. |

#### CompassDirection

Enumerates compass directions.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| UNDEFINED | 0 | Undefined direction. |
| NORTH | 1 | North. |
| NORTH_EAST | 2 | Northeast. |
| EAST | 3 | East. |
| SOUTH_EAST | 4 | Southeast. |
| SOUTH | 5 | South. |
| SOUTH_WEST | 6 | Southwest. |
| WEST | 7 | West. |
| NORTH_WEST | 8 | Northwest. |

#### ExposureCategory

Enumerates the UV exposure levels.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| UNDEFINED | 0 | Undefined level. |
| VERY_LOW | 1 | Weakest. |
| LOW | 2 | Weak. |
| MODERATE | 3 | Moderate. |
| HIGH | 4 | Strong. |
| VERY_HIGH | 5 | Very strong. |

#### MoonPhaseType

Enumerates moon phase categories.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| UNDEFINED | 0 | Undefined category. |
| NEW | 1 | New moon. |
| WAXING_CRESCENT | 2 | Waxing crescent. |
| FIRST_QUARTER | 3 | First quarter moon. |
| WAXING_GIBBOUS | 4 | Waxing gibbous. |
| FULL | 5 | Full moon. |
| WANING_GIBBOUS | 6 | Waning gibbous. |
| LAST_QUARTER | 7 | Last quarter moon. |
| WANING_CRESCENT | 8 | Waning crescent. |

#### Precipitation

Enumerates precipitation types.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| NONE | 0 | No precipitation. |
| HAIL | 1 | Hail. |
| RAIN | 2 | Rain. |
| SLEET | 3 | Sleet. |
| SNOW | 4 | Snow. |

#### AlertLevel

Enumerates alert levels.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| BLUE | 1 | Blue alert. |
| YELLOW | 2 | Yellow alert. |
| ORANGE | 3 | Orange alert. |
| RED | 4 | Red alert. |
| OTHER | 5 | Other. |
| WHITE | 6 | White alert. |
| BLACK | 7 | Black alert. |

#### AlertType

Enumerates alert types.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| TYPHOON | 1 | Typhoon. |
| RAIN_STORM | 2 | Rainstorm. |
| SNOW_STORM | 3 | Snowstorm. |
| COLD_WAVE | 4 | Cold wave. |
| GALE | 5 | Gale. |
| SAND_STORM | 6 | Dust storm. |
| HEAT_WAVE | 7 | High temperature. |
| DROUGHT | 8 | Drought. |
| LIGHTNING | 9 | Lightning. |
| HAIL | 10 | Hail. |
| FROST | 11 | Frost. |
| HEAVY_FOG | 12 | Heavy fog. |
| HAZE | 13 | Haze. |
| ROAD_ICING | 14 | Icy roads. |
| OTHER | 15 | Other. |
| THUNDER_AND_GALE | 17 | Lightning and gale. |
| FOREST_FIRE_RISK | 18 | Forest fire risk. |
| COLD | 19 | Cold. |
| DUST_HAZE | 20 | Dust haze. |
| COOLING | 21 | Temperature drop. |
| ROAD_ICE_AND_SNOW | 22 | Icy and snow-covered roads. |
| DRY_HOT_WIND | 23 | Dry-hot wind. |
| HAZE_VERY_UNHEALTHY | 24 | Severe air pollution. |
| FROZEN | 25 | Freezing. |
| HEAVY_FOG_AT_SEA | 26 | Fog at sea. |
| THUNDERSTORM_AND_GALE | 27 | Thunderstorm and gale. |
| CONTINUOUS_LOW_TEMPERATURE | 28 | Continuous low temperature. |
| THICK_DUST | 29 | Dense suspended dust. |
| TORNADO | 30 | Tornado. |
| LOW_TEMPERATURE_FREEZE_INJURY | 31 | Low temperature leading to freeze injury. |
| GALE_AT_SEA | 32 | Gale at sea. |
| LOW_TEMPERATURE_FREEZING_RAIN_AND_SNOW | 33 | Low-temperature weather with rain, snow, and freezing conditions. |
| SEVERE_CONVECTION | 34 | Severe convective storm. |
| OZONE | 35 | Ozone. |
| HEAVY_SNOW | 36 | Heavy snow. |
| HEAVY_RAINFALL | 37 | Torrential rain. |
| STRONG_COOLING | 38 | Steep temperature drop. |
| SNOW_DISASTER | 39 | Blizzard. |
| FOREST_GRASSLAND_FIRE_RISK | 40 | Forest (grassland) fire risk. |
| THUNDERSTORM | 41 | Thunderstorm. |
| SEVERE_COLD | 42 | Extreme cold. |
| SAND_DUST | 43 | Sand and dust. |
| THUNDERSTORM_AND_GALE_AT_SEA | 44 | T-storm and gale at sea. |
| LIGHTNING_AT_SEA | 45 | Lightning at sea. |
| TYPHOON_AT_SEA | 46 | Typhoon at sea. |
| LOW_TEMPERATURE | 47 | Low temperature. |
| GEOLOGICAL_HAZARD | 48 | Geological hazard. |
| GEOLOGICAL_HAZARD_AND_METEOROLOGICAL_RISK | 49 | Geological hazard and meteorological risk. |
| FLUSH_FLOOD | 50 | Flash flood. |
| GRASSLAND_FIRE_RISK | 51 | Grassland fire risk. |
| THUNDER_RAIN_AND_GALE | 52 | T-storm and gale. |

#### AqiCategory

Enumerates air quality categories.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| UNDEFINED | 0 | Undefined category. |
| EXCELLENT | 1 | Excellent. |
| GOOD | 2 | Good. |
| SLIGHT | 3 | Lightly polluted. |
| MODERATE | 4 | Moderately polluted. |
| HEAVY | 5 | Heavily polluted. |
| SEVERE | 6 | Severely polluted. |

#### WeatherIndexType

Enumerates weather index types.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| UNDEFINED | 0 | Undefined type. |
| DRESSING | 1 | Dressing index. |
| MOTION | 2 | Workout index. |
| COLD | 3 | Cold index. |
| CAR_WASHING | 4 | Car washing index. |
| TOURISM | 5 | Tourism index. |
| SUN_PROTECTION | 7 | Sun protection index. |
| FISHING | 8 | Fishing index. |
| MORNING_EXERCISE | 10 | Morning exercise index. |
| ALLERGY | 24 | Allergy index. |
| SKIING | 31 | Ski index. |
| STARGAZING | 34 | Stargazing index. |

#### TideCategory

Enumerates tide types.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Weather.Core

**Device behavior differences:** For 5.0.5(17) and earlier versions, this API is supported on phones, tablets, and PCs/2-in-1 devices, but does not work on other devices. For 5.1.0(18) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, and wearables. For 6.1.0(23) and later versions, this API is supported on phones, tablets, PCs/2-in-1 devices, wearables, and TVs.

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| UNDEFINED | 0 | Undefined type. |
| HIGH | 1 | High tide. |
| LOW | 2 | Low tide. |
