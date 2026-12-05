---
title: "Displaying a Map"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-presenting
fileName: map-presenting
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Map Creation"
updated: "2026-12-02 11:48:30"
---
# Displaying a Map

#### Use Cases

Starting from 5.0.3(15), the logo scaling and 3D globe view functions are supported. Starting from 5.1.1(19), the indoor map and scale unit setting functions are supported. Starting from 6.0.0(20), the map language setting function is supported. Starting from 6.1.0(23), the function of setting city lighting effect for the 3D globe view is supported. Starting from 26.0.0, the function of replacing the 3D globe view background is supported.

This section describes how to use the map components [MapComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-mapcomponent#mapcomponent) and [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) to display a map, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/6hgzjFkJStKI5BYXVvzdfw/en-us_image_0000002828670297.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=8513D0161DB072365D76D99A509AD75DD6374008455A0AF9A8381E00AF359FE9)

#### API Description

The map display function is mainly provided by [MapComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-mapcomponent#mapcomponent). For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-mapcomponent).

| API | Description |
| --- | --- |
| [mapCommon.MapOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mapoptions) | Sets initialization attributes of a map component. |
| [MapComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-mapcomponent#mapcomponent)(mapOptions: [mapCommon.MapOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mapoptions), mapCallback: AsyncCallback<[map.MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller)>) | Map component. |
| [map.MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) | Main entry class for map operations. It provides access for all map-related methods. It provides the following functions: switching the map type (such as standard map and empty map), changing the map status (coordinates of the map center point and zoom level), adding Markers, drawing geometric shapes (including MapPolyline, MapPolygon, and MapCircle), and listening for various events. |

#### Development Procedure

#### Map Display

1. Import required modules of Map Kit.
  ```
  import { MapComponent, mapCommon, map } from '@kit.MapKit';
  import { AsyncCallback } from '@kit.BasicServicesKit';
  ```
2. Create the map initialization parameter **mapOptions** and set the coordinates of the map center point and zoom level.
  Obtain a [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) object in callback mode to operate the map.
  Call the [MapComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-mapcomponent#mapcomponent) component and pass the **mapOptions** and **mapCallback** parameters to initialize the map.
  ```
  @Entry
  @Component
  struct MapPresentingDemo {
    // ...
    private TAG = 'MapPresentingDemo';
    private mapOptions?: mapCommon.MapOptions;
    private callback?: AsyncCallback<map.MapComponentController>;
    private mapController?: map.MapComponentController;
    private mapEventManager?: map.MapEventManager;
  
    aboutToAppear(): void {
      // Map initialization parameters used to set the coordinates of the map center point and zoom level.
      this.mapOptions = {
        position: {
          target: {
            latitude: 39.9,
            longitude: 116.4
          },
          zoom: 10
        }
      };
  
      // Map initialization callback.
      this.callback = async (err, mapController) => {
        if (!err) {
          // Obtain the controller class of the map to operate the map.
          this.mapController = mapController;
          this.mapEventManager = this.mapController.getEventManager();
          let callback = () => {
            console.info(this.TAG, `on-mapLoad`);
          }
          this.mapEventManager.on('mapLoad', callback);
        } else {
          console.error(`Failed to initialize the map. Code: ${err.code}; message: ${err.message}`);
        }
      };
    }
  
    // This is called each time the page is displayed, for example, during page redirection or when the app is switched to the foreground. It works only for the custom components decorated using @Entry.
    onPageShow(): void {
      // You are advised to call the show method of the map component to switch to the foreground.
      if (this.mapController) {
        this.mapController.show();
      }
    }
  
    // This is called each time the page is hidden, for example, during page redirection or when the app is switched to the background. It works only for the custom components decorated using @Entry.
    onPageHide(): void {
      // You are advised to call the hide method of the map component to switch to the background.
      if (this.mapController) {
        this.mapController.hide();
      }
    }
  
    build() {
      // ...
        Stack() {
          // Call the MapComponent component to initialize the map.
          MapComponent({ mapOptions: this.mapOptions, mapCallback: this.callback }).width('100%').height('100%');
        }
  
        // ...
    }
  }
  ```
3. Run the project, and you can view the map in your app, as shown in the screenshot below.
  If the map fails to be loaded, see [Map Not Displayed](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-faq-1).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/pxrSZFm6QO-s3bogBI7HdQ/en-us_image_0000002800270410.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=920ED5A91341F977F9113B4EDF314644D20B299A82161568CF85FCC1DF219092)

#### Setting Map Attributes

The following table describes attributes of [MapOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mapoptions).

| Attribute | Description |
| --- | --- |
| mapType | Map type. The default value is [MapType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#maptype).STANDARD. |
| position | Map camera position. |
| bounds | Map display box. |
| minZoom | Minimum zoom level of a map, which ranges from 2 to 20. The default value is **2**. |
| maxZoom | Maximum zoom level of a map, which ranges from 2 to 20. The default value is **20**. |
| rotateGesturesEnabled | Indicates whether to support rotate gestures. The default value is **true**. |
| scrollGesturesEnabled | Indicates whether to support scroll gestures. The default value is **true**. |
| zoomGesturesEnabled | Indicates whether to support zoom gestures. The default value is **true**. |
| tiltGesturesEnabled | Indicates whether to support tilt gestures. The default value is **true**. |
| zoomControlsEnabled | Indicates whether to display the zoom control. The default value is **true**. |
| myLocationControlsEnabled | Indicates whether to display the **my-location** icon. The default value is **false**. |
| compassControlsEnabled | Indicates whether to display the compass control. The default value is **true**. |
| scaleControlsEnabled | Indicates whether to display the scale control. The default value is **false**. |
| alwaysShowScaleEnabled | Indicates whether to always display the scale control. The default value is **false**. |
| padding | Padding between the map and edges. |
| styleId | Custom style ID. |
| dayNightMode | Day/Dark mode. The default value is [DayNightMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#daynightmode).DAY (day mode). |
| logoScale | Logo scaling ratio. The value range is [0.8, 1]. The default value is **1**. |
| sphereEnabled | Indicates whether to enable the 3D globe view. The default value is **false**. |
| indoorMapEnabled | Indicates whether to enable the indoor map. The default value is **false**. |
| scaleUnit | Map scale unit, metric or imperial. The default value is [ScaleUnit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#scaleunit).METRIC_UNIT (metric unit). |

1. Set **mapType**. For details, please refer to [Changing the Map Type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-type).
2. Set **myLocationControlsEnabled** to display the **my-location** icon.
  Set **myLocationControlsEnabled** to **true** in **mapOptions** to display the **my-location** icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/HADlxGJdRu-7oGjD3zmZ5A/en-us_image_0000002800110474.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=169D2DC6FD34B878E203DBAB51C811E4E145789601161F646D995118FC3A4896). The following shows a configuration example.
  You can also call the method of the [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) object to display the **my-location** icon. For details, please refer to [Showing My Location](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-location).
  ```
  this.mapOptions = {
    position: {
      target: {
        latitude: 39.9,
        longitude: 116.4
      },
      zoom: 10
    },
    myLocationControlsEnabled: true
  };
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/twlDsb_xSGaW7eGcOU0myA/en-us_image_0000002828550369.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=28EF970C043B1971865F164A6A56DF5CD3C3107A8CC2863719E9D04AB57F8B29)
3. Display the scale.
  Set **scaleControlsEnabled** to **true** in **mapOptions** to display the scale. The following shows a configuration example.
  ```
  this.mapOptions = {
    position: {
      target: {
        latitude: 39.9,
        longitude: 116.4
      },
      zoom: 10
    },
    scaleControlsEnabled: true
  };
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/EA-6mBv0ToWizXDY7TRLgA/en-us_image_0000002828670299.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=33C381EA0FF3EDF0B90AAFDD0224211BFFCA8EE4160DD165E230D7C8266825EE)

#### Enabling the BuildingOverlay

Call the [setBuildingEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setbuildingenabled) method of the [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) object to enable the BuildingOverlay. Users can zoom in on the map to level 16 or above, and use two fingers to swipe upward on the screen to tilt the map to view the BuildingOverlay effect.

```
this.mapController.setBuildingEnabled(true);
```

The following figure illustrates the effects.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/SxeQ7WlhS8OGfJcWGAgKEA/en-us_image_0000002800270412.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=BEDD18269FA0C79660335AC9B8E3E93B03F179B9B15311CC8B0D4A7C74A9180E)

#### Switching Between the Map Foreground and Background

You can use the [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) object to manage the lifecycle of a map page switching between foreground and background. When an app triggers a switchover between the foreground and background on a map page, the **show/hide** function can be called in the page lifecycle to apply for or release resources.

**Switch the map to the foreground:**

```
// This is called each time the page is displayed, for example, during page redirection or when the app is switched to the foreground. It works only for the custom components decorated using @Entry.
onPageShow(): void {
  // You are advised to call the show method of the map component to switch to the foreground.
  if (this.mapController) {
    this.mapController.show();
  }
}
```

**Switch the map to the background:**

```
// This is called each time the page is hidden, for example, during page redirection or when the app is switched to the background. It works only for the custom components decorated using @Entry.
onPageHide(): void {
  // You are advised to call the hide method of the map component to switch to the background.
  if (this.mapController) {
    this.mapController.hide();
  }
}
```

#### Dark Mode

Map Kit provides two methods to set the dark mode of a map: during map initialization and after map creation.

Method 1: During map initialization

Set the **dayNightMode** parameter in the map initialization parameters. The options are **DAY** (day mode), **NIGHT** (dark mode), and **AUTO** (automatic mode). If **dayNightMode** is set to **AUTO**, the map's dark mode will follow the system. If the system has enabled the dark mode, the map uses the dark mode. Otherwise, the map uses the day mode.

```
this.mapOptions = {
  position: {
    target: {
      latitude: 39.9,
      longitude: 116.4
    },
    zoom: 10
  },
  myLocationControlsEnabled: true,
  // Set the map to the dark mode.
  dayNightMode: mapCommon.DayNightMode.NIGHT
};
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/0tzN3WbtTE28AhO-bTlBGA/en-us_image_0000002800110476.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=36B7E1591BE0FD62063FE0A4C9DCFD20DA2CD41E62C1A73EF732D257D55B6425)

Method 2: After map creation

After the map is created, call the [setDayNightMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setdaynightmode) method of the [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) object to set the dark mode. Set the parameter in the following example to **AUTO**, and enable the dark mode of the system. Then the map automatically changes to the dark mode.

```
// Set the map to the auto mode.
this.mapController.setDayNightMode(mapCommon.DayNightMode.AUTO);
```

#### Indoor Map

The indoor map allows users to view floor plans to check the interior layout of places such as shopping malls, museums, and hospitals.

Map Kit provides two methods to enable the indoor map: during map initialization and after map creation.

Method 1: During map initialization

During map initialization, set **indoorMapEnabled** to **true** in the initialization parameter [MapOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mapoptions). The indoor map and the floor selector control are only visible at map zoom level 17 and above. Users can switch between different indoor map floors using the floor selector control in the lower left corner.

```
this.mapOptions = {
  position: {
    target: {
      latitude: 31.979227,
      longitude: 118.762245
    },
    zoom: 18
  },
  // Enable the indoor map.
  indoorMapEnabled: true
};
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/87hcKAlXRMCdE2nKzzDTdw/en-us_image_0000002828550371.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD57F6A2B376F34A5B6747639525904B30D95DD692A6981C60ACF131FF86D461)

Method 2: After map creation

After the map is created, call the [setIndoorMapEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setindoormapenabled) method of the [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) object to enable the indoor map. In the following example, after the indoor map is enabled, the [isIndoorMapEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#isindoormapenabled) method is called to check whether the indoor map is enabled, and the [setFloorControlsPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setfloorcontrolsposition) method is called to set the position of the floor selector control. The [switchIndoorMapFloor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#switchindoormapfloor) method is also provided to switch to a specified indoor building and floor.

```
// Enable the indoor map.
this.mapController.setIndoorMapEnabled(true);
// Check whether the indoor map is enabled.
let isIndoorMapEnabled: boolean = this.mapController.isIndoorMapEnabled();
console.info('indoorMapEnabled is:' + isIndoorMapEnabled);
// Set the position of the floor selector control.
this.mapController.setFloorControlsPosition({
  positionX: 500,
  positionY: 500
});
// Switch to a specified floor. Replace the first input parameter with the required building ID and the second with the floor, for example, 1F or B1.
this.mapController.switchIndoorMapFloor('822588304363886720', '3F');
```

You can call the [on('indoorMapEnter')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapeventmanager#onindoormapenter) method to listen for indoor map access events and the [on('indoorMapExit')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapeventmanager#onindoormapexit) method to listen for indoor map exit events.

```
let callbackEnter = (indoorMapInfo: map.IndoorMapInfo) => {
  console.info(this.TAG, `on-indoorMapEnter`);
};
let callbackExit = () => {
  console.info(this.TAG, `on-indoorMapExit`);
};
// Callback of listening for indoor map access events.
this.mapEventManager.on('indoorMapEnter', callbackEnter);
// Callback of listening for indoor map exit events.
this.mapEventManager.on('indoorMapExit', callbackExit);
```

#### Setting the Logo Scaling Ratio

Map Kit provides two methods to set the logo scaling ratio of a map: during map initialization and after map creation.

Method 1: During map initialization

Set the **logoScale** parameter in the map initialization parameters. The value range is [0.8, 1], and the default value is **1**.

```
// Method 1: During map initialization
this.mapOptions = {
  position: {
    target: {
      latitude: 39.9,
      longitude: 116.4
    },
    zoom: 10
  },
  myLocationControlsEnabled: true,
  // Set the logo scaling ratio to 0.9.
  logoScale: 0.9
};
```

Method 2: After map creation

1. After the map is created, call the [setLogoScale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setlogoscale) method of the [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) object to set the logo scaling ratio.
  ```
  // Set the logo scaling ratio to 0.9.
  this.mapController.setLogoScale(0.9);
  ```
2. Obtain the logo scaling ratio.
  Call the [getLogoScale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#getlogoscale) method of the [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) object to obtain the current logo scaling ratio.
  ```
  // Obtain the logo scaling ratio.
  let logoScale: number = this.mapController.getLogoScale();
  ```

#### Enabling the 3D Globe View

Map Kit provides two methods to enable the 3D globe view: during map initialization and after map creation.

After the 3D globe view is enabled, users can clearly view the 3D globe when the zoom level is less than 4.

Method 1: During map initialization

Set the parameter indicating whether to enable the 3D globe view to **true** in the map initialization parameters. The default value is **false**.

```
// Method 1: During map initialization
this.mapOptions = {
  position: {
    target: {
      latitude: 39.9,
      longitude: 116.4
    },
    zoom: 2
  },
  // Enable the 3D globe view.
  sphereEnabled: true
};
```

Method 2: After map creation

After the map is created, call the [setSphereEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setsphereenabled) method of the [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) object to enable the 3D globe view. You can call the [isSphereEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#issphereenabled) method of the [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) object to check whether the 3D globe view is enabled.

```
// Enable the 3D globe view.
this.mapController.setSphereEnabled(true);
// Check whether the 3D globe view is enabled.
let result: boolean = this.mapController.isSphereEnabled();
```

The following figure illustrates the effects.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/TiNX3uTRQEqsAUP2fp9aZw/en-us_image_0000002828670303.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B6EF4FC6FD56983D106EC75BFD3993EB37D0EB8CD5BD7958EE5F4E6A3F84F71)

#### Enabling the City Lighting Effect

Call the [setSphereEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setsphereenabled-2)(enabled: boolean, animateDuration: number, cityLight: boolean) method of the [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) object to enable the city lighting effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/O9Kn1QSPQjylBrg9ABB-RA/en-us_image_0000002800270414.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=63AD94DB20A9FAF25FFED7C832CB274591699C257A1E70539DB0771D1DCCA4DE)

#### Replacing the 3D Globe View Background

Replacing the 3D globe view background can be used to display global flight routes, cross-border routes, and visualized international logistics routes from the real perspective of the Earth.

```
let mSphereOptions: mapCommon.SphereParams =
  {
    // Enable the sunlight effect for the sphere.
    sunLightEnabled: true,
    // Enable the city light effect for the sphere.
    cityLightEnabled: true,
    // Set the animation duration to 1000 ms.
    animateDuration: 1000,
    // The image must be stored in the resources/base/media directory.
    backgroundImage: $r('app.media.bg_compress'),
    coverageImage: $r('app.media.coverage_icon')
  };
await this.mapController.setSphereMapEnabled(true, mSphereOptions);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/ePv0UEERThuhzd-WtqlZcg/en-us_image_0000002800110478.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=35DE7C1349E2A2E6940515BA8E9C2318AB1195EA4AD2C2F1B552EABA8B67071E)
