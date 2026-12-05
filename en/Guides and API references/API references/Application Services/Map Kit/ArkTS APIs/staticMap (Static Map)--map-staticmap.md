---
title: "staticMap (Static Map)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-staticmap
fileName: map-staticmap
lang: en
section: "Guides and API references > API references > Application Services > Map Kit > ArkTS APIs"
updated: "2026-12-02 11:55:06"
---
# staticMap (Static Map)

This module provides APIs for obtaining a static map.

**Since:** 4.1.0(11)

#### Modules to Import

```
import { staticMap } from '@kit.MapKit';
```

#### getMapImage

getMapImage(options: StaticMapOptions): Promise<image.PixelMap>

Creates a static map image based on the provided parameters. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| options | [StaticMapOptions](#staticmapoptions) | Yes | Static map parameters. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Promise used to return [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap), which can be rendered or saved as an image file. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-map).

| ID | Error Message |
| --- | --- |
| 401 | Invalid input parameter. |
| 1002600001 | System internal error. |
| 1002600002 | Failed to connect to the Map Kit server. |
| 1002600003 | App authentication failed. |
| 1002600004 | The Map permission is not enabled. |
| 1002600005 | The network is unavailable. |
| 1002600006 | The API call times exceed the quota. |
| 1002600007 | The API QPS exceeds the quota. |
| 1002600008 | The API is in arrears. |
| 1002600009 | The API has not subscribed to any pay-as-you-go package. |
| 1002600010 | The server is busy. Please wait and try again. |

**Example:**

```
let staticMapOptions: staticMap.StaticMapOptions = {
  location: {
    latitude: 39.9,
    longitude: 116.4
  },
  zoom: 3,
  imageWidth: 10,
  imageHeight: 10
};
await staticMap.getMapImage(staticMapOptions);
```

#### getMapImage

getMapImage(context: common.Context, options: StaticMapOptions): Promise<image.PixelMap>

Creates a static map image based on the provided parameters. The context can be passed. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 5.0.0(12).

**System capability:** SystemCapability.Map.Core

**Since:** 5.0.0(12)

**Parameters:**

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context) | Yes | Context. |
| options | [StaticMapOptions](#staticmapoptions) | Yes | Static map parameters. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Promise used to return [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap), which can be rendered or saved as an image file. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-map).

| ID | Error Message |
| --- | --- |
| 401 | Invalid input parameter. |
| 1002600001 | System internal error. |
| 1002600002 | Failed to connect to the Map Kit server. |
| 1002600003 | App authentication failed. |
| 1002600004 | The Map permission is not enabled. |
| 1002600005 | The network is unavailable. |
| 1002600006 | The API call times exceed the quota. |
| 1002600007 | The API QPS exceeds the quota. |
| 1002600008 | The API is in arrears. |
| 1002600009 | The API has not subscribed to any pay-as-you-go package. |
| 1002600010 | The server is busy. Please wait and try again. |

**Example:**

```
let staticMapOptions: staticMap.StaticMapOptions = {
  location: {
    latitude: 39.9,
    longitude: 116.4
  },
  zoom: 3,
  imageWidth: 10,
  imageHeight: 10
};
await staticMap.getMapImage(this.getUIContext().getHostContext(), staticMapOptions);
```

#### StaticMapOptions

Defines parameters of a static map image.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| location | [mapCommon.LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng) | No | No | Coordinates of the map center point. **Atomic service API:** This API can be used in atomic services since version 4.1.0(11). |
| zoom | number | No | No | Map zoom level, which must be an integer ranging from 2 to 17. If a decimal is passed, it will be rounded down. **Atomic service API:** This API can be used in atomic services since version 4.1.0(11). |
| imageWidth | number | No | No | Image width. If **scale** is set to **1**, the value range of this parameter is (0, 1024]. If **scale** is set to **2**, the value range of this parameter is (0, 512]. The unit is px. **Atomic service API:** This API can be used in atomic services since version 4.1.0(11). |
| imageHeight | number | No | No | Image height. If **scale** is set to **1**, the value range of this parameter is (0, 1024]. If **scale** is set to **2**, the value range of this parameter is (0, 512]. The unit is px. **Atomic service API:** This API can be used in atomic services since version 4.1.0(11). |
| scale | number | No | Yes | Map image resolution level. The value can be **1** or **2**. The default value is **1**. The actual height of the returned image is **scale** × **imageHeight**, and the width is **scale** × **imageWidth**. The unit is px. **Atomic service API:** This API can be used in atomic services since version 4.1.0(11). |
| logoAlignment | [mapCommon.LogoAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#logoalignment) | No | Yes | Map logo alignment mode. The default value is **BOTTOM_START**, indicating the lower left corner. **Atomic service API:** This API can be used in atomic services since version 4.1.0(11). |
| markers | Array<[StaticMapMarker](#staticmapmarker)> | No | Yes | Adds Markers to the map image. **Atomic service API:** This API can be used in atomic services since version 4.1.0(11). **NOTE** Loading network icon resources affects network performance. You are advised to use no more than three icons. |
| path | [StaticMapPath](#staticmappath) | No | Yes | Path to be added to the map image. **Atomic service API:** This API can be used in atomic services since version 4.1.0(11). |
| dayNightMode | [mapCommon.DayNightMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#daynightmode) | No | Yes | Day/Night mode. The default value is [mapCommon.DayNightMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#daynightmode).DAY. **Since:** 5.0.0(12) **Atomic service API:** This API can be used in atomic services since version 5.0.0(12). |

**Example:**

```
let staticMapOptions: staticMap.StaticMapOptions = {
  location: {
    latitude: 39.9,
    longitude: 116.4
  },
  zoom: 3,
  imageWidth: 10,
  imageHeight: 10
};
```

#### StaticMapMarker

Defines the position of a Marker.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| location | [mapCommon.LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng) | No | No | Marker coordinates. |
| icon | string | No | Yes | Custom icon of a Marker. The value must start with **http://** or **https://**. If no icon is set or the icon does not meet the requirements, the default icon will be used. **NOTE** The icon must be in PNG format, no larger than 16 KB in size, and with dimensions no greater than 128 × 128 pixels. |
| defaultIconSize | [IconSize](#iconsize) | No | Yes | Default icon size. If the default icon is used, specify its size. The default value is [IconSize](#iconsize).NORMAL, indicating the medium size. If **icon** takes effect, **defaultIconSize** does not take effect. |
| font | string | No | Yes | Name of a Marker. The default value is **''**. If the name exceeds the display limit, the overflowing part will be replaced with an ellipsis (...). |
| fontColor | number | No | Yes | Text color of a Marker, in ARGB format. The default value is **0xff000000** (black). |
| rotation | number | No | Yes | Rotation angle of the icon of a Marker. (This parameter takes effect only for custom icons.) 0 degrees is due north, and angles increase clockwise. The value range is [0, 360]. The default value is **0**. |

**Example:**

```
let staticMapMarker: staticMap.StaticMapMarker = {
  location: {
    latitude: 50,
    longitude: 126
  },
  icon: 'https://icons.iconarchive.com/icons/papirus-team/papirus-apps/48/pingus-icon-icon.png',
  font: 'statics',
  fontColor: 0xff000000,
  rotation: 180,
  defaultIconSize: staticMap.IconSize.TINY
};
```

#### StaticMapPath

Defines information about the path to be added to a map image.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| locations | Array<[mapCommon.LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng)> | No | No | Coordinates of a path. |
| color | number | No | Yes | Path color, in ARGB format. The default value is **0xff000000** (black). |
| fillColor | number | No | Yes | Fill color of a path, in ARGB format. If it is set, the path forms a polygon. The default value is **0x00000000** (transparent). |
| width | number | No | Yes | Width of a path, in px. The value ranges from 0 (excluded) to 1024. The default value is **5**. Invalid values are not processed. |

**Example:**

```
let staticMapPath: staticMap.StaticMapPath = {
  locations: [
    { latitude: 50, longitude: 126 },
    { latitude: 50.3, longitude: 126 },
    { latitude: 50.3, longitude: 126.3 },
    { latitude: 49.7, longitude: 126 },
    { latitude: 50, longitude: 126 }
  ],
  color: 0xff00ff00,
  fillColor: 0xff0000ff,
  width: 15
};
```

#### IconSize

Enumerates the default icon sizes of a Marker on the static map image.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

| Name | Value | Description |
| --- | --- | --- |
| TINY | 0 | Minimum icon. |
| SMALL | 1 | Small icon. |
| NORMAL | 2 | Medium-sized icon. |

**Example:**

```
let iconSize: staticMap.IconSize = staticMap.IconSize.TINY;
```
