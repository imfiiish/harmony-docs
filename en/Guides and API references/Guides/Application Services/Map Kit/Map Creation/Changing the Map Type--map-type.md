---
title: "Changing the Map Type"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-type
fileName: map-type
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Map Creation"
updated: "2026-12-02 11:48:43"
---
# Changing the Map Type

#### Use Cases

Starting from 6.0.0(20), the satellite map and hybrid map are supported.

Map Kit supports the following types of maps:

- **STANDARD**: standard map, which shows roads, buildings, and natural features such as rivers.
- **NONE**: empty map without any data.
- **TERRAIN**: topographic map, which is a standard map that provides a clear and complete depiction of terrain features, while still retaining other map elements such as administrative boundaries, POIs, and building footprints.
- **SATELLITE**: satellite map, which shows satellite imagery. It is available only in China. It is applicable to scenarios that require high-precision geographic information.
- **HYBRID**: hybrid map, which displays both satellite imagery and road network information. It is applicable to navigation apps that require both satellite images and road network information to enhance practicality and guidance.

**Figure 1** Standard map

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/IGeg_4bWSPazgKaCpC5wTA/en-us_image_0000002828550373.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=03B2A4532ABE4B34A097D6353215B1C731A0E1846ACD5357C934A2E57FA9FE3E)

**Figure 2** Empty map

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/-E7dKNSHT4eBtuHJNhnKXg/en-us_image_0000002828670305.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCCD78EC3F81BED2B4E53B67F3EB4F7B54946EF19BCBCD3AD2BBA4D895B173D7)

**Figure 3** Terrain map

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/HzGjRKOkSRSlQyN1VWsBuA/en-us_image_0000002800270416.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BCFEC30AFF3A739E51B3D8732FF3C7E46DDADC37D75ADB3623836141CC234BF)

**Figure 4** Satellite map

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/esOdHngiTemTBpwqLDbGHQ/en-us_image_0000002800110480.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=A64354EACB26D2FA6C6548865EE0A99F2D82D419A8F6C947EFA505EFA4E4F43E)

**Figure 5** Hybrid map

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/5go7tbpZRWWDJBljzKlfPg/en-us_image_0000002828550375.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D565DDE61F16E5D6D1987EEDA99C13F9F91AAEB23A12E1084438E5CAC990774)

#### API Description

Map Kit provides two methods to set the map type.

Method 1: During initialization, set **mapType** in [MapOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mapoptions) to determine the map type to display.

| Attribute | Description |
| --- | --- |
| mapCommon.MapOptions.mapType | Map type in the map initialization parameter. |

Method 2: After a map is created, dynamically set the map type by using the [setMapType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setmaptype) method.

| API | Description |
| --- | --- |
| [setMapType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setmaptype)(mapType: [mapCommon.MapType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#maptype)): void | Sets the map type. |

#### Development Procedure

1. Import required modules.
  ```
  import { mapCommon } from '@kit.MapKit';
  ```
2. Set the map type.
  Method 1:
  During map initialization, add the **mapType** attribute with value [mapCommon.MapType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#maptype).STANDARD to the **mapOptions** parameter.
  ```
  this.mapOptions = {
    position: {
      target: {
        latitude: 31.984410259206815,
        longitude: 118.76625379397866
      },
      zoom: 15
    },
    mapType: mapCommon.MapType.STANDARD
  };
  ```
  The following figure illustrates the effects.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/FBnOLkTMRCSh00bYnG276Q/en-us_image_0000002828670307.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D802EE8A1DB4C73D6FFA7F46F4C316047C74E7C7E31428E5617DEDDCC5F62CD)
  Method 2: After a map is created, call the [setMapType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setmaptype) method to set the map type to terrain map. The terrain effect is only visible at a zoom level ranging from 5 to 14.
  ```
  this.mapController.setMapType(mapCommon.MapType.TERRAIN);
  ```
  The following figure illustrates the effects.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/4rzIaQoRRlqtAzbnB8Nk5g/en-us_image_0000002800270418.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=200621D560E9AD51BFCB296BFC4281BB152F65B7EEF05E06DA55C754A0A4CEAC)
