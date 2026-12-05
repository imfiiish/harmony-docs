---
title: "Administrative Division Selection"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-location-division
fileName: map-location-division
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Map Picker"
updated: "2026-12-02 11:48:53"
---
# Administrative Division Selection

#### Use Cases

Starting from 6.1.1(24), the division selection control allows users to specify the maximum display level.

This section describes how to integrate the division selection control. This control does not apply to wearables.

This control can load the administrative division information of the world or a specified country or region and display the information in a tree structure. The following functions are supported:

- View the lower-level divisions of an administrative division.
- Recommend popular administrative divisions.
- Launch the administrative division selection control in a subwindow, suitable for wide-screen devices.

**Figure 1** Selecting the country/region

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/RQXm5cjfTdevdoT9nbA20A/en-us_image_0000002828550419.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=7989FC7AE2C7FDF7EA5E2D0EC23F4E59340EDF1CDFCCC6728D3E7E9EB3D61649)

**Figure 2** Selecting the province and city

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/tIedlL96RH-3ZlCB2yNDVQ/en-us_image_0000002828670351.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=D65D766AB4555D32923BEBD1829D72CB2B2815D3AD026BF146E58BBB4B30ACF5)

**Figure 3** Searching for an area

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/yKrSwRNTR52_TqHngBWQvw/en-us_image_0000002800270462.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=A91231DE7ACFBBCB5AC5E846C92932AC9BDEFB3625DD2C15D1CBDDD5B6FC1895)

**Figure 4** Launching the administrative division selection control in a subwindow

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/FFaRWcqSQE-4Slc0JL6Erg/en-us_image_0000002800110526.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF549A5169CB6A2B7C8FA45A63C0C13380B58E75AAECF373E8A714E4A3AF339B)

#### Constraints

To use this function, the following condition must be met:

- The device must be a phone, tablet, or PC/2-in-1 device.

#### API Description

Functions of this control are mainly provided by the [selectDistrict](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#selectdistrict) method in the [sceneMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap) namespace. For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap).

| API | Description |
| --- | --- |
| [DistrictSelectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#districtselectoptions) | Initial options on the division selection page. |
| [selectDistrict](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#selectdistrict)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), options: [DistrictSelectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#districtselectoptions)): Promise<[DistrictSelectResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#districtselectresult)> | Displays the division selection page. |
| [DistrictSelectResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#districtselectresult) | Division selection result. |

#### Development Procedure

1. Import required modules.
  ```
  import { sceneMap } from '@kit.MapKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Create request parameters for division selection and call the [selectDistrict](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap#selectdistrict) method to display the division selection page.
  ```
  let districtSelectOptions: sceneMap.DistrictSelectOptions = {
    countryCode: "CN",
    // Enable page displaying in a subwindow.
    subWindowEnabled: true,
    // Maximum display level of the division selection control.
    maxAdminLevel: 3
  };
  // Display the division selection page.
  sceneMap.selectDistrict(this.getUIContext().getHostContext(), districtSelectOptions).then((data) => {
    console.info("SelectDistrict", "Succeeded in selecting district.");
  }).catch((err: BusinessError) => {
    console.error("SelectDistrict", `Failed to select district, code: ${err.code}, message: ${err.message}`);
  });
  ```
