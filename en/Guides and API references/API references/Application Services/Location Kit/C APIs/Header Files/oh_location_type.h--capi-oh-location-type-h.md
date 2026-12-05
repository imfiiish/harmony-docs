---
title: "oh_location_type.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h
fileName: capi-oh-location-type-h
lang: en
section: "Guides and API references > API references > Application Services > Location Kit > C APIs > Header Files"
updated: "2026-12-02 11:55:12"
---
# oh_location_type.h

#### Overview

Defines common attributes of the location service.

**Reference file**: <LocationKit/oh_location_type.h>

**Library**: liblocation_ndk.so

**System capability**: SystemCapability.Location.Location.Core

**Since**: 13

**Related module**: [Location](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [Location_BasicInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-basicinfo) | Location_BasicInfo | Defines the struct for the basic location information. |
| [Location_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-info) | Location_Info | Defines the struct for the location information. |
| [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig) | Location_RequestConfig | Defines the struct for the location request configuration. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [Location_ResultCode](#location_resultcode) | Location_ResultCode | Enumerates error codes of the location service. |
| [Location_UseScene](#location_usescene) | Location_UseScene | Enumerates use scenes in a location request. |
| [Location_PowerConsumptionScene](#location_powerconsumptionscene) | Location_PowerConsumptionScene | Enumerates power consumption scenarios in a location request. |
| [Location_SourceType](#location_sourcetype) | Location_SourceType | Defines the source of location information. |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [bool OH_LocationInfo_IsFromMock(Location_Info* location)](#oh_locationinfo_isfrommock) | - | Checks whether the location information is from the mock location feature. **Since:** 26.0.0 |
| [Location_BasicInfo OH_LocationInfo_GetBasicInfo(Location_Info* location)](#oh_locationinfo_getbasicinfo) | - | Obtains basic location information. |
| [Location_ResultCode OH_LocationInfo_GetAdditionalInfo(Location_Info* location, char* additionalInfo, uint32_t length)](#oh_locationinfo_getadditionalinfo) | - | Obtains the additional information in the location information. |
| [typedef void (*Location_InfoCallback)(Location_Info* location, void* userData)](#location_infocallback) | Location_InfoCallback | Defines the callback for receiving reported location information. |
| [Location_RequestConfig* OH_Location_CreateRequestConfig(void)](#oh_location_createrequestconfig) | - | Creates a **Location_RequestConfig** instance. |
| [void OH_Location_DestroyRequestConfig(Location_RequestConfig* requestConfig)](#oh_location_destroyrequestconfig) | - | Destroys the **Location_RequestConfig** instance and reclaims the memory. |
| [void OH_LocationRequestConfig_SetUseScene(Location_RequestConfig* requestConfig, Location_UseScene useScene)](#oh_locationrequestconfig_setusescene) | - | Sets the use scene in the location request configuration. **useScene** takes precedence over **powerConsumptionScene** in [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig). If **useScene** is set, **powerConsumptionScene** is invalid. Otherwise, **powerConsumptionScene** takes effect. If neither of the two parameters is set, the default value of **useScene** is [LOCATION_USE_SCENE_DAILY_LIFE_SERVICE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_usescene) and **powerConsumptionScene** is invalid. |
| [void OH_LocationRequestConfig_SetPowerConsumptionScene(Location_RequestConfig* requestConfig, Location_PowerConsumptionScene powerConsumptionScene)](#oh_locationrequestconfig_setpowerconsumptionscene) | - | Sets the power consumption scene in the location request configuration. |
| [void OH_LocationRequestConfig_SetInterval(Location_RequestConfig* requestConfig, int interval)](#oh_locationrequestconfig_setinterval) | - | Sets the location reporting interval in the location request configuration. |
| [void OH_LocationRequestConfig_SetCallback(Location_RequestConfig* requestConfig, Location_InfoCallback callback, void* userData)](#oh_locationrequestconfig_setcallback) | - | Sets the callback function. |

#### Enum Description

#### Location_ResultCode

```
enum Location_ResultCode
```

**Description**

Enumerates error codes of the location service.

**Since**: 13

| Enum Item | Description |
| --- | --- |
| LOCATION_SUCCESS = 0 | Operation success. |
| LOCATION_PERMISSION_DENIED = 201 | Permission denied. |
| LOCATION_INVALID_PARAM = 401 | The parameter is invalid. Possible causes: 1. The input parameter is a null pointer. 2. The parameter value is out of the value range. |
| LOCATION_NOT_SUPPORTED = 801 | Function not supported due to limited device capabilities. |
| LOCATION_SERVICE_UNAVAILABLE = 3301000 | Location service unavailable. |
| LOCATION_SWITCH_OFF = 3301100 | Location switch disabled. |

#### Location_UseScene

```
enum Location_UseScene
```

**Description**

Enumerates use scenes in a location request.

**Since**: 13

| Enum Item | Description |
| --- | --- |
| LOCATION_USE_SCENE_NAVIGATION = 0x0401 | Indicates the navigation scenario. Applicable to scenarios where the real-time location of a device is obtained outdoors, such as in-vehicle and walking navigation. Mainly uses GNSS positioning technology to provide positioning services, with high power consumption. |
| LOCATION_USE_SCENE_SPORT = 0x0402 | Sport scenario. Applicable when your application needs to record user trajectories, for example, the track recording function of sports applications. This option mainly uses the GNSS positioning technology and therefore the power consumption is relatively high. |
| LOCATION_USE_SCENE_TRANSPORT = 0x0403 | Travel scenario. This option is applicable to user travel scenarios, such as taxi hailing and public transportation. This option mainly uses the GNSS positioning technology and therefore the power consumption is relatively high. |
| LOCATION_USE_SCENE_DAILY_LIFE_SERVICE = 0x0404 | Daily life services. This option is applicable when your application only needs the approximate location in scenarios such as when the user is browsing news, shopping online, and ordering food. It mainly uses the network positioning technology and therefore the power consumption is relatively low. |

#### Location_PowerConsumptionScene

```
enum Location_PowerConsumptionScene
```

**Description**

Enumerates power consumption scenarios in a location request.

**Since**: 13

| Enum Item | Description |
| --- | --- |
| LOCATION_HIGH_POWER_CONSUMPTION = 0x0601 | High power consumption. The mode mainly uses the GNSS positioning technology. The system uses the network positioning technology as an alternative to provide the location service for your application until the GNSS can provide stable location results. During the continuous location process, the network positioning technology is used if the GNSS location result cannot be obtained within 30 seconds. This policy can lead to significant hardware resource consumption and power consumption. |
| LOCATION_LOW_POWER_CONSUMPTION = 0x0602 | Low power consumption. This mode is applicable when your application only needs the approximate location in scenarios such as when the user is browsing news, shopping online, and ordering food. It mainly uses the network positioning technology and therefore the power consumption is relatively low. |
| LOCATION_NO_POWER_CONSUMPTION = 0x0603 | No power consumption. Your application does not proactively start the location service. When responding to another application requesting the same location service, the system marks a copy of the location result to your application. |

#### Location_SourceType

```
enum Location_SourceType
```

**Description**

Defines the source of location information.

**Since**: 13

| Enum Item | Description |
| --- | --- |
| LOCATION_SOURCE_TYPE_GNSS = 1 | GNSS positioning technology. |
| LOCATION_SOURCE_TYPE_NETWORK = 2 | Network positioning technology. |
| LOCATION_SOURCE_TYPE_INDOOR = 3 | Indoor high-precision positioning technology. |
| LOCATION_SOURCE_TYPE_RTK = 4 | Outdoor high-precision positioning technology. |

#### Function Description

#### OH_LocationInfo_IsFromMock()

```
bool OH_LocationInfo_IsFromMock(Location_Info* location)
```

**Description**

Checks whether the location information is from the mock location feature.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [Location_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-info)* location | Pointer to the location information struct. A non-null pointer must be passed in, which can be obtained in [Location_InfoCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_infocallback). |

**Returns**

| Type | Description |
| --- | --- |
| bool | Whether the location is from the mock location feature. The value **true** indicates that the location is from the mock location feature, and **false** indicates that the location is from the real system location result. |

#### OH_LocationInfo_GetBasicInfo()

```
Location_BasicInfo OH_LocationInfo_GetBasicInfo(Location_Info* location)
```

**Description**

Obtains basic location information.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [Location_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-info)* location | Pointer to the location information struct. A non-null pointer must be passed. The pointer can be obtained from [Location_InfoCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_infocallback). |

**Returns**

| Type | Description |
| --- | --- |
| [Location_BasicInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-basicinfo) | Struct for the basic location information. For details, see [Location_BasicInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-basicinfo). |

#### OH_LocationInfo_GetAdditionalInfo()

```
Location_ResultCode OH_LocationInfo_GetAdditionalInfo(Location_Info* location, char* additionalInfo, uint32_t length)
```

**Description**

Obtains the additional information in the location information.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [Location_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-info)* location | Pointer to the location information struct. A non-null pointer needs to be passed in. This pointer can be obtained from [Location_InfoCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_infocallback). |
| char* additionalInfo | Non-null pointer of the char type. This variable is used to store the additional location information in JSON format. The pointer and the corresponding memory are created by the caller. It is recommended that the memory be greater than or equal to 256 bytes. If a null pointer is passed in, an error code is returned. |
| uint32_t length | Memory size of **additionalInfo**. |

**Returns**

| Type | Description |
| --- | --- |
| [Location_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) | Operation result. For details, see [Location_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode). [LOCATION_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if additional information obtained successfully; [LOCATION_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the input **location** or **additionalInfo** is a null pointer, 2. or the value of the input **length** is too small, that is, the memory size of **additionalInfo** is too small, which is unable to save the complete additional information. |

#### Location_InfoCallback()

```
typedef void (*Location_InfoCallback)(Location_Info* location, void* userData)
```

**Description**

Defines the callback for receiving reported location information.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [Location_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-info)* location | Pointer to the [Location_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-info) instance, which carries the latest location information. The memory occupied by the instance will be reclaimed when [Location_InfoCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_infocallback) is complete. Before that, call APIs such as [OH_LocationInfo_GetBasicInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#oh_locationinfo_getbasicinfo) to obtain the location information. |
| void* userData | Pointer to the **userData** struct or object. This parameter is passed in through [OH_LocationRequestConfig_SetCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#oh_locationrequestconfig_setcallback). |

#### OH_Location_CreateRequestConfig()

```
Location_RequestConfig* OH_Location_CreateRequestConfig(void)
```

**Description**

Creates a **Location_RequestConfig** instance.

**Since**: 13

**Returns**

| Type | Description |
| --- | --- |
| [Location_RequestConfig*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig) | Pointer to the [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig) instance. If **NULL** is returned, the operation has failed. The probable cause is that the application address space is full. |

#### OH_Location_DestroyRequestConfig()

```
void OH_Location_DestroyRequestConfig(Location_RequestConfig* requestConfig)
```

**Description**

Destroys the **Location_RequestConfig** instance and reclaims the memory.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig)* requestConfig | Pointer to the [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig) instance, which is created using [OH_Location_CreateRequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#oh_location_createrequestconfig). |

#### OH_LocationRequestConfig_SetUseScene()

```
void OH_LocationRequestConfig_SetUseScene(Location_RequestConfig* requestConfig, Location_UseScene useScene)
```

**Description**

Sets the use scene in the location request configuration.

**useScene** takes precedence over **powerConsumptionScene** in [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig).

If **useScene** is set, **powerConsumptionScene** is invalid.

Otherwise, **powerConsumptionScene** takes effect.

If neither of the two parameters is set, the default value of **useScene** is [LOCATION_USE_SCENE_DAILY_LIFE_SERVICE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_usescene) and **powerConsumptionScene** is invalid.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig)* requestConfig | Pointer to the [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig) instance, which is created using [OH_Location_CreateRequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#oh_location_createrequestconfig). |
| [Location_UseScene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_usescene) useScene | Use scene in the location request. The default value is [LOCATION_USE_SCENE_DAILY_LIFE_SERVICE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_usescene). For details, see [Location_UseScene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_usescene). |

#### OH_LocationRequestConfig_SetPowerConsumptionScene()

```
void OH_LocationRequestConfig_SetPowerConsumptionScene(Location_RequestConfig* requestConfig, Location_PowerConsumptionScene powerConsumptionScene)
```

**Description**

Sets the power consumption scene in the location request configuration.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig)* requestConfig | Pointer to the [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig) instance, which is created using [OH_Location_CreateRequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#oh_location_createrequestconfig). |
| [Location_PowerConsumptionScene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_powerconsumptionscene) powerConsumptionScene | Power consumption scene in the location request. The default value is [LOCATION_LOW_POWER_CONSUMPTION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_powerconsumptionscene). For details, see [Location_PowerConsumptionScene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_powerconsumptionscene). |

#### OH_LocationRequestConfig_SetInterval()

```
void OH_LocationRequestConfig_SetInterval(Location_RequestConfig* requestConfig, int interval)
```

**Description**

Sets the location reporting interval in the location request configuration.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig)* requestConfig | Pointer to the [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig) instance, which is created using [OH_Location_CreateRequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#oh_location_createrequestconfig). |
| int interval | Location reporting interval, in seconds. The value must be greater than or equal to **1**. The default value is **1**. |

#### OH_LocationRequestConfig_SetCallback()

```
void OH_LocationRequestConfig_SetCallback(Location_RequestConfig* requestConfig, Location_InfoCallback callback, void* userData)
```

**Description**

Sets a callback for sign generation.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig)* requestConfig | Pointer to the [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig) instance, which is created using [OH_Location_CreateRequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#oh_location_createrequestconfig). |
| [Location_InfoCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_infocallback) callback | Pointer to the callback function, which is used to receive location information changes. For details, see [Location_InfoCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_infocallback). |
| void* userData | Pointer to the **userData** struct or object. This pointer is returned to the caller as an input parameter when the callback function is executed. |
