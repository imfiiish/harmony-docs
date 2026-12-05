---
title: "@ohos.wifiext (WLAN Extension)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifiext
fileName: js-apis-wifiext
lang: en
section: "Guides and API references > API references > System > Network > Connectivity Kit > APIs No Longer Maintained"
updated: "2026-12-02 12:01:38"
---
# @ohos.wifiext (WLAN Extension)

This module provides Wi-Fi extension APIs for non-universal products.

The initial APIs of this module are supported since API version 8. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs described in this document are intended only for non-universal products, such as routers. They should not be used for universal products.

The APIs provided by this module are no longer maintained since API version 9. You are advised to use [@ohos.wifiManagerExt (WLAN Extension)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanagerext).

#### Modules to Import

```
import wifiext from '@ohos.wifiext';
```

#### wifiext.enableHotspot(deprecated)

enableHotspot(): boolean;

Enables the Wi-Fi hotspot.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManagerExt.enableHotspot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanagerext#wifimanagerextenablehotspotdeprecated) instead.

**Required permissions**: ohos.permission.MANAGE_WIFI_HOTSPOT_EXT

**System capability**: SystemCapability.Communication.WiFi.AP.Extension

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if the operation is successful; returns **false** otherwise. |

#### wifiext.disableHotspot(deprecated)

disableHotspot(): boolean;

Disables the Wi-Fi hotspot.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManagerExt.disableHotspot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanagerext#wifimanagerextdisablehotspotdeprecated) instead.

**Required permissions**: ohos.permission.MANAGE_WIFI_HOTSPOT_EXT

**System capability**: SystemCapability.Communication.WiFi.AP.Extension

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if the operation is successful; returns **false** otherwise. |

#### wifiext.getSupportedPowerModel(deprecated)

getSupportedPowerModel(): Promise<Array<PowerModel>>

Obtains the supported power models. This API uses a promise to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManagerExt.getSupportedPowerMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanagerext#wifimanagerextgetsupportedpowermode) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.AP.Extension

**Return value**

| Type | Description |
| --- | --- |
| Promise<Array<[PowerModel](#powermodel)>> | Promise used to return the power models obtained. |

#### PowerModel

Enumerates the power models.

**System capability**: SystemCapability.Communication.WiFi.AP.Extension

| Name | Value | Description |
| --- | --- | --- |
| SLEEPING | 0 | Sleeping |
| GENERAL | 1 | General |
| THROUGH_WALL | 2 | Through_wall |

#### wifiext.getSupportedPowerModel(deprecated)

getSupportedPowerModel(callback: AsyncCallback<Array<PowerModel>>): void

Obtains the supported power models. This API uses an asynchronous callback to return the result.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManagerExt.getSupportedPowerMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanagerext#wifimanagerextgetsupportedpowermode) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.AP.Extension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<Array<[PowerModel](#powermodel)>> | Yes | Callback used to return the result. If the operation is successful, **err** is **0** and **data** is the power models obtained. If the operation fails, **err** is not **0**. |

#### wifiext.getPowerModel(deprecated)

getPowerModel(): Promise<PowerModel>

Obtains the power model. This API uses a promise to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManagerExt.getPowerMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanagerext#wifimanagerextgetpowermode) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.AP.Extension

**Return value**

| Type | Description |
| --- | --- |
| Promise<[PowerModel](#powermodel)> | Promise used to return the power models obtained. |

#### wifiext.getPowerModel(deprecated)

getPowerModel(callback: AsyncCallback<PowerModel>): void

Obtains the power model. This API uses an asynchronous callback to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManagerExt.getPowerMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanagerext#wifimanagerextgetpowermode-1) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.AP.Extension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<[PowerModel](#powermodel)> | Yes | Callback used to return the result. If the operation is successful, **err** is **0** and **data** is the power model obtained. If the operation fails, **err** is not **0**. |

#### wifiext.setPowerModel(deprecated)

setPowerModel(model: PowerModel) : boolean;

Sets the power mode.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManagerExt.setPowerMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanagerext#wifimanagerextsetpowermodedeprecated) instead.

**Required permissions**: ohos.permission.MANAGE_WIFI_HOTSPOT_EXT

**System capability**: SystemCapability.Communication.WiFi.AP.Extension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| model | [PowerModel](#powermodel) | Yes | Power model to set. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if the operation is successful; returns **false** otherwise. |
