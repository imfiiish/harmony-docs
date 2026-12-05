---
title: "Location Selection"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-location-selecting
fileName: map-location-selecting
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Map Picker"
updated: "2026-12-02 11:48:45"
---
# Location Selection

#### Use Cases

This section describes how to integrate the location selection control. You can use this control to quickly implement location selection on a map without developing a map page. This control does not apply to smart watches.

**Figure 1** Location selection page

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/q9kgyJ8-SByUMyhzhG46FA/en-us_image_0000002800270460.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEC2CC267B7F90D9A29590119BD87D5AB6E5DDE44C850E00C68ABA84A564B60A)

**Figure 2** Location selection

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/s7-ruGkWTYqcWqPLp-sxdw/en-us_image_0000002800110524.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=D064924912BB2606CC205A13145DC76D20B465C0B03F6C51328DBC44DE8789A7)

#### Constraints

To use this function, the following condition must be met:

- The device must be a phone, tablet, or PC/2-in-1 device.

#### API Description

Functions of this control are mainly provided by the [chooseLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#chooselocation) method in the [sceneMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap) namespace. For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap).

| API | Description |
| --- | --- |
| [LocationChoosingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#locationchoosingoptions) | Parameters for location selection. |
| [chooseLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#chooselocation)(context: common.[UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), options: [LocationChoosingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#locationchoosingoptions)): Promise<[LocationChoosingResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#locationchoosingresult)> | Selects a location. |
| [LocationChoosingResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#locationchoosingresult) | Result of location selection. |

#### Development Procedure

1. Import required modules.
  ```
  import { sceneMap } from '@kit.MapKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { common } from '@kit.AbilityKit';
  ```
2. Create location selection parameters and call the [chooseLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#chooselocation) method to display the location selection page.
  ```
  let locationChoosingOptions: sceneMap.LocationChoosingOptions = {
    // Coordinates of the map center point.
    location: {
      latitude: 39.91804051376904,
      longitude: 116.3970536796932
    },
    // Display the search control.
    searchEnabled: true,
    // Display nearby POIs.
    showNearbyPoi: true
  };
  // Display the location selection page.
  sceneMap.chooseLocation(this.getUIContext().getHostContext() as common.UIAbilityContext,
    locationChoosingOptions).then((data) => {
    console.info('ChooseLocation', 'Succeeded in choosing location.');
  }).catch((err: BusinessError) => {
    console.error('ChooseLocation', `Failed to choose location, code: ${err.code}, message: ${err.message}`);
  });
  ```
