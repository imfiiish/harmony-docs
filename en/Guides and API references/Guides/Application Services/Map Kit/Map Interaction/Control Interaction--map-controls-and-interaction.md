---
title: "Control Interaction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-controls-and-interaction
fileName: map-controls-and-interaction
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Map Interaction"
updated: "2026-12-02 11:48:31"
---
# Control Interaction

#### Use Cases

Starting from 6.1.0(23), the function of setting the map approval number in the lower left corner of a map is supported.

This section describes how to use map controls.

Controls refer to a series of components floating on a map component for operating the map, such as the zoom icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/sUqRHTRGSgWVt1g4FAlzjQ/en-us_image_0000002800110490.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A5A4B270B5DDC9440A1B1F189E7014381F39EFB5EA63A5A19F3A22CCFA2B872), location icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/GS4gF7kHSlWcXl5eNq3qFw/en-us_image_0000002828550385.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=A171CDD8E7529D63DF306B41DFDBF8BC8C7611C0A9E0286609763848001B3DD2), and scale ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/utomoiS-TtuJnjr14BL4Zg/en-us_image_0000002828670317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7DC5CD252F36A032B1C67FB7BB5E807BF92871A1CA340AEA09EF535A4B32CBB).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/g65AMmXDS8yJNRn1EhMoxg/en-us_image_0000002800270428.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DFD8ADBFA000C0437FEC551703CFC4D464FAD3699D49A5D899EC6B5E27F92F4)

#### API Description

The following table describes the map control APIs. Controls can be enabled or disabled in either of the following ways:

- During map initialization, set whether to enable controls in the initialization parameter [MapOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mapoptions). For details, please refer to [Displaying a Map](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-presenting).
- Call the **set** method provided by [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) to enable or disable related controls.

| API | Description |
| --- | --- |
| [setZoomControlsEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setzoomcontrolsenabled)(enabled: boolean): void | Sets whether to enable the zoom control. |
| [setMyLocationEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setmylocationenabled)(myLocationEnabled: boolean): void | Sets whether to enable the **my-location** layer. |
| [setMyLocationControlsEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setmylocationcontrolsenabled)(enabled: boolean): void | Sets whether to enable the **my-location** icon. |
| [setScaleControlsEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setscalecontrolsenabled)(enabled: boolean): void | Sets whether to enable the scale. |
| [setScalePosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setscaleposition)(point: [mapCommon.MapPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mappoint)): void | Sets the position of the scale control. |
| [setAlwaysShowScaleEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setalwaysshowscaleenabled)(enabled: boolean): void | Sets whether to always display the scale. |
| [setCompassControlsEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setcompasscontrolsenabled)(enabled: boolean): void | Sets whether to enable the compass. |
| [setLogoAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setlogoalignment)(alignment: [mapCommon.LogoAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#logoalignment)): void | Sets the map logo alignment mode. |
| [setApproveNumberEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setapprovenumberenabled)(enabled: boolean): void | Sets whether to display the map approval number. The map approval number can be displayed only when the routing location is in China. |

#### Development Procedure

Obtain a **mapController** object during map initialization. For details about the map initialization function, please refer to [Displaying a Map](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-presenting).

#### Zoom Controls

Map Kit provides built-in zoom controls, which are enabled by default.

```
// Enable zoom controls.
this.mapController.setZoomControlsEnabled(true);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/MVLzxS8HSk-gk-SEYPNi4Q/en-us_image_0000002800110492.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC126FAD87D14117941BB047DF88ECA3CF03E445C279E5C446DED9A13EF2A7E7)

#### Scale

Map Kit provides a built-in scale control, which is disabled by default.

```
// Enable the scale control.
this.mapController.setScaleControlsEnabled(true);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/2Ha-l57XTzKPkmjs-pI9Fg/en-us_image_0000002828550387.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=9274CF3BE6CDA756EC86EBFC5A0319A7A42585B24E76A8F8EE83E7972530203B)

**Adjusting the scale position:**

Use the [setScalePosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setscaleposition) method to set the position of the scale control.

```
let point: mapCommon.MapPoint = {
  // Use the upper left corner of the current map component as the origin and pan the map 1000 pixels to the right.
  positionX: 1000,
  // Use the upper left corner of the current map component as the origin and pan the map 1000 pixels downwards.
  positionY: 1000
};
this.mapController.setScalePosition(point);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/baOpoh3XREe3r73covSZXw/en-us_image_0000002828670319.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA687B3EB8BAB7C4FA29BEAC67E949BAED6D549CC84188873DCCAE941299B294)

**Obtaining the scale at the current level:**

Use the [getScaleLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#getscalelevel) method to obtain the scale at the current level.

```
let level = this.mapController.getScaleLevel();
```

**Obtaining the height and width of the scale control:**

Use the [getScaleControlsHeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#getscalecontrolsheight) and [getScaleControlsWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#getscalecontrolswidth) methods to obtain the height and width of the current scale control, respectively.

```
// Obtain the height of the scale control.
let height = this.mapController.getScaleControlsHeight();
// Obtain the width of the scale control.
let width = this.mapController.getScaleControlsWidth();
```

**Setting the scale control to be always displayed:**

Use the [setAlwaysShowScaleEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setalwaysshowscaleenabled) method to set the scale control to be always displayed and use the [isAlwaysShowScaleEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#isalwaysshowscaleenabled) method to check whether the scale control is always displayed.

```
// Set the scale control to be always displayed.
this.mapController.setAlwaysShowScaleEnabled(true);
// Check whether the scale control is always displayed.
let scaleEnabled: boolean = this.mapController.isAlwaysShowScaleEnabled();
```

#### Compass

Map Kit provides a built-in compass control, which is enabled by default. The control is displayed in the upper right corner of the map by default. If this control is enabled, when the map is not oriented toward due north or is tilted, the compass icon will appear in the upper right corner of the map. The user can tap the compass icon to rotate the map to due north and cancel the tilt. If this control is enabled, when the map is oriented toward due north and is not tilted, the compass icon will be hidden. If this control is disabled, the compass icon will not be displayed.

```
// Enable the compass control.
this.mapController.setCompassControlsEnabled(true);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/hcAqy4SWSXaXa3sVkS-FdQ/en-us_image_0000002800270430.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DDF62296A1CBF72EC072DAFFA40983FBA00DFF931094EA4173B88AB7BC743AE)

**Adjusting the compass position:**

Use the [setCompassPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setcompassposition) method to set the position of the compass control.

```
let point: mapCommon.MapPoint = {
  // Use the upper left corner of the current map component as the origin and pan the map 1000 pixels to the right.
  positionX: 1000,
  // Use the upper left corner of the current map component as the origin and pan the map 1000 pixels downwards.
  positionY: 1000
};
this.mapController.setCompassPosition(point);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/dLipYxhWSyGNsKQr46OcyA/en-us_image_0000002800110494.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE9AAB287D40F3ED219D4AE2EEA4B9EE00962A10E3E414ED6008DCD3AB806AB9)

#### Map Logo

Map Kit provides the [setLogoAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setlogoalignment) method to adjust the map logo alignment mode and the [setLogoPadding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setlogopadding) method to adjust the padding between the map edges and the logo. Note that the map logo cannot be covered. You can use the [setLogoPadding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setlogopadding) method to set the padding to prevent the logo from being covered.

```
// Place the map logo in the lower right corner.
this.mapController.setLogoAlignment(mapCommon.LogoAlignment.BOTTOM_END);
// Set the padding between the logo and map edges, measured in pixels.
let padding: mapCommon.Padding = {
  right: 50,
  bottom: 50
};
this.mapController.setLogoPadding(padding);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/UXt7Q-wzT5Oh0e_lAYD5lA/en-us_image_0000002828550389.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=309524E2312CCBC28491298981A0158C289852B982336695A8B28E2CFD8D918B)

#### Map Approval Number

A map approval number is a unique identifier issued by the state after reviewing map products. It signifies that the map has officially passed inspection by the State Bureau of Surveying and Mapping of China.

Map Kit uses the [setApproveNumberEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setapprovenumberenabled) method to display the map approval number, as shown in the lower left corner of the following figure.

```
// Display the map approval number.
this.mapController?.setApproveNumberEnabled(true);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/9aqWGpTNT2GChDtWNJFVfw/en-us_image_0000002828670321.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=0836AC38F9FF9E6194A1B2B68290F2D2A301A32DDB61B820B668345BD885929F)
