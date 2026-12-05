---
title: "Place Details Display"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-location-details
fileName: map-location-details
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Map Picker"
updated: "2026-12-02 11:48:34"
---
# Place Details Display

#### Use Cases

This section describes how to integrate the place details display control. This control provides you with a convenient implementation solution for displaying place details, eliminating the need to develop the map page yourself. This control also allows users to start navigation by tapping **Directions** or initiate a ride request by tapping the ride hailing icon next to **Directions**.

**Figure 1** Place details

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/AxbYY4FFT8OU92duCoOq8g/en-us_image_0000002828670349.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC9E420350A98BBF01BEE25D1C84D110EA8698B5B5F2CEC23DECCD4CBA3CE53B)

#### Constraints

To use this function, the following condition must be met:

- The device must be a phone, tablet, or PC/2-in-1 device.

#### API Description

Functions of this control are mainly provided by the [queryLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#querylocation) method in the [sceneMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap) namespace. For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap).

| API | Description |
| --- | --- |
| [LocationQueryOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#locationqueryoptions) | Parameters for querying place details. |
| [queryLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#querylocation)(context: common.[UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), options: [LocationQueryOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#locationqueryoptions)): Promise<void> | Queries place details. |

#### Development Procedure

1. Import required modules.
  ```
  import { sceneMap } from '@kit.MapKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { common } from '@kit.AbilityKit';
  ```
2. Create parameters for querying place details and call the [queryLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#querylocation) method to display the place details page.
  ```
  // Method 1: Pass siteId.
  let queryLocationOptions: sceneMap.LocationQueryOptions = {
    siteId: "922207154068557824"
  };
  // Display the place details page.
  sceneMap.queryLocation(this.getUIContext().getHostContext() as common.UIAbilityContext, queryLocationOptions)
    .then(() => {
      console.info("QueryLocation", "Succeeded in querying location.");
    })
    .catch((err: BusinessError) => {
      console.error("QueryLocation", `Failed to query Location, code: ${err.code}, message: ${err.message}`);
    });
  
  // Method 2: Pass location and name.
  let queryLocationOptions: sceneMap.LocationQueryOptions = {
    location: {
      latitude: 39.9175,
      longitude: 116.3972
    },
    name: 'The Palace Museum'
  };
  // Display the place details page.
  sceneMap.queryLocation(this.getUIContext().getHostContext() as common.UIAbilityContext, queryLocationOptions)
    .then(() => {
      console.info("QueryLocation", "Succeeded in querying location.");
    })
    .catch((err: BusinessError) => {
      console.error("QueryLocation", `Failed to query Location, code: ${err.code}, message: ${err.message}`);
    });
  ```
