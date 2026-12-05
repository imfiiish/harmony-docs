---
title: "Location Positioning"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-positioning
fileName: bpta-positioning
lang: en
section: "Best practices > Feature development > Application Services "
updated: "2026-11-23 13:49:22"
---
# Location Positioning

#### Overview

In real-world app development, mobile device location information is frequently required for scenarios such as local weather inquiry, ride hailing, travel navigation, and movement path tracking. Location Kit provides two positioning methods: GNSS positioning and network positioning, as described in the following table.

| Positioning Method | Description | Advantage |
| --- | --- | --- |
| GNSS positioning | Locates a mobile device by using the location algorithm offered by the device chip to compute the location information provided by the Global Navigation Satellite System, for example, GPS, GLONASS, BeiDou, and Galileo. | Precise positioning |
| Network positioning | Locates a device through WLAN, Bluetooth, or base station positioning. | Fast positioning |

By leveraging the system's location positioning capabilities, you can obtain real-time and accurate location information across various development scenarios. This document will introduce four common positioning scenarios and provide their specific implementation solutions to help you better understand the basic principles and development processes of location positioning.

- Current location positioning: Obtains the device's current location information. You can apply this capability to multiple service scenarios, such as food delivery location tracking and ride hailing.
- Real-time location positioning: Continuously obtains the device's real-time location information. You can apply this capability to scenarios requiring real-time positioning, such as walking navigation and driving travel.
- Background location positioning: Continues to obtain location information even when the app switches to the background. You can apply this capability to scenarios such as real-time recording of movement trajectories in background applications.
- Historical location retrieval: Obtains the system's cached latest location, which is the most recent historical positioning information. You can use this capability to obtain location information when the device's network signal is weak or when system power consumption is a concern.

#### Current Location Positioning

You can set appropriate positioning policies to obtain the device's current location information based on actual service requirements. Different positioning policies correspond to different positioning methods described in [Table 1](#table1916823418349).

**How to Implement**

Location Kit provides the [getCurrentLocation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetcurrentlocation-2) API to obtain current location information. This API requires users to set key parameters within the location request options, including positioning priority and single positioning timeout. Location request information is divided into two types: [CurrentLocationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#currentlocationrequest) and [SingleLocationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#singlelocationrequest12). The positioning priorities corresponding to these two types are [LocationRequestPriority](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#locationrequestpriority) and [LocatingPriority](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#locatingpriority12).

**How to Develop**

1. Apply for the required location permissions. For details, see Applying for Location Permissions or Application Permission Request.
2. Instantiate the location request object to determine the current location positioning policy. Take the instantiation of a SingleLocationRequest object as an example. Set the positioning priority to PRIORITY_LOCATING_SPEED (fast positioning preferred) and the positioning timeout interval to 10 seconds. The sample code is as follows:
  ```
  let request: geoLocationManager.SingleLocationRequest = {
    locatingPriority: 0x502,
    locatingTimeoutMs: 10000
  };
  ```
3. Call getCurrentLocation() to obtain current location information based on the positioning policy.
  ```
  geoLocationManager.getCurrentLocation(request).then((location: geoLocationManager.Location) => {
    // ...
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, TAG, `getCurrentLocationPosition failed, code: ${err.code}, message: ${err.message}`);
    // ...
  });
  ```
4. Call getAddressesFromLocation() to convert the coordinate information into the corresponding geographical location description.
  ```
  geoLocationManager.getAddressesFromLocation(reverseGeocodeRequest, async (err, data) => {
    if (data) {
      this.address = data[0]?.placeName || '';
      // ...
    } else {
      hilog.error(0x0000, TAG, `getAddressesFromLocation failed, code: ${err.code}, message: ${err.message}`);
      // ...
    }
  });
  ```
5. View the effect of current location positioning.
  **Figure 1**Obtaining the current location information 
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/oPu_BnpaSUGVOAXzgM-HDg/en-us_image_0000002795564770.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCFCDF5A2294AA20FDDD17847FA72D237E36F6C076A1BE5201B51E5E484AC20B)

#### Real-time Location Positioning

You can set appropriate positioning policies to continuously obtain device location information based on actual [user activity scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#useractivityscenario12) or [power consumption scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#powerconsumptionscenario12). Different positioning policies correspond to different positioning methods described in [Table 1](#table1916823418349).

**How to Implement**

You can subscribe to location changes through the [on('locationChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanageronlocationchange) API to continuously obtain the device location information. Before that, you need to instantiate a [LocationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#locationrequest) or [ContinuousLocationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#continuouslocationrequest12) object, and set an appropriate positioning scenario and location information reporting interval.

**How to Develop**

1. Apply for the required location permissions. For details, see Applying for Location Permissions or Application Permission Request.
2. Instantiate the location request object to determine the continuous location positioning policy. Take the instantiation of a ContinuousLocationRequest object as an example. Set the positioning scenario to NAVIGATION and the location information reporting interval to 1 second. The sample code is as follows:
  ```
  let request: geoLocationManager.ContinuousLocationRequest = {
    interval: 1,
    locationScenario: 0x401
  };
  ```
3. Call on('locationChange') based on the positioning policy to subscribe to location changes and initiate a location request to continuously obtain the current device location information.
  ```
  geoLocationManager.on('locationChange', request, this.locationChange);
  ```
4. In the callback function of on('locationChange'), call getAddressesFromLocation() to convert the coordinate information into the corresponding geographical location description.
  ```
  geoLocationManager.getAddressesFromLocation(reverseGeocodeRequest, async (err, data) => {
    if (data) {
      this.address = data[0]?.placeName || '';
      // ...
    } else {
      hilog.error(0x0000, TAG, `getAddressesFromLocation failed, code: ${err.code}, message: ${err.message}`);
      // ...
    }
  });
  ```
5. When location information is no longer needed, promptly cancel the location change subscription and delete the corresponding location request to reduce device power consumption.
  ```
  try {
    geoLocationManager.off('locationChange', this.locationChange);
  } catch (err) {
    hilog.error(0x0000, TAG, `offLocationChange failed, code: ${err.code}, message: ${err.message}`);
  }
  ```
6. View the effect of real-time location positioning.
  **Figure 2**Obtaining real-time location information 
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/A3agm4iKTyKGHuYgTQ1F1g/en-us_image_0000002824004809.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FCD507448B9E472E1C93EE37D8C571ADE96A5141B9FF451A89DDF7E252F76E4)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/euhul_slT7m_ZO7CfTUVNw/en-us_image_0000002823964823.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DCDFA316C8A5EE10ABF0BBD5535EA0D305C12119B1CC029DCC4A6D1935566F8)

#### Background Location Positioning

When an app switches to the background and still needs to obtain device location information, you can use this method for background location positioning.

**How to Implement**

Background location positioning requires the **ohos.permission.LOCATION_IN_BACKGROUND** permission for the app to access location in the background and the **ohos.permission.KEEP_BACKGROUND_RUNNING** permission for the application to run in the background. After obtaining the required permissions, start a [continuous task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task) with [BackgroundMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resourceschedule-backgroundtaskmanager#backgroundmode) set to **LOCATION**, and call [on('locationChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanageronlocationchange) in its callback function to subscribe to location changes. This way, the application continuously obtains the current location information while running in the background.

**How to Develop**

1. Apply for the required background location permissions. For details, see Applying for Location Permissions or Application Permission Request.
2. In the module.json5 file, declare the continuous task permission and set BackgroundMode of the continuous task to LOCATION.
  Apply for the continuous task permission.
  ```
  {
    "name": "ohos.permission.KEEP_BACKGROUND_RUNNING",
    "reason": "$string:running_background",
    "usedScene": {
      "abilities": [
        "EntryAbility"
      ],
      "when": "always"
    }
  },
  ```
  Set **BackgroundMode** of the continuous task to **LOCATION**.
  ```
  "abilities": [
    {
      // ...
      "backgroundModes": [
        "location"
      ],
      // ...
    }
  ],
  ```
3. Start the continuous task, and subscribe to location changes in its callback function. Then, initiate a location request, and continuously obtain the current location information in the background.
  Sample code for starting a continuous task:
  ```
  startContinuousTask(): void {
    let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    if (!context) {
      return;
    }
    let wantAgentInfo: wantAgent.WantAgentInfo = {
      wants: [
        {
          bundleName: context.abilityInfo.bundleName,
          abilityName: context.abilityInfo.name
        }
      ],
      operationType: wantAgent.OperationType.START_ABILITY,
      requestCode: 1,
      wantAgentFlags: [wantAgent.WantAgentFlags.UPDATE_PRESENT_FLAG]
    };
  
    wantAgent.getWantAgent(wantAgentInfo).then((wantAgentObj) => {
      backgroundTaskManager.startBackgroundRunning(context,
        backgroundTaskManager.BackgroundMode.LOCATION, wantAgentObj).then(() => {
        this.onLocationChange();
        hilog.info(0x0000, TAG, 'startBackgroundRunning succeeded');
      }).catch((err: BusinessError) => {
        hilog.error(0x0000, TAG, `startBackgroundRunning failed, cause:  ${JSON.stringify(err)}`);
      });
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, TAG, `getWantAgent failed, cause:  ${JSON.stringify(err)}`);
    });
  }
  ```
  Sample code for subscribing to location changes:
  ```
  onLocationChange(): void {
    let request: geoLocationManager.ContinuousLocationRequest = {
      interval: 1,
      locationScenario: 0x401
    };
    try {
      geoLocationManager.on('locationChange', request, this.locationChange);
      // ...
    } catch (err) {
      hilog.error(0x0000, TAG, `onLocationChange failed, code: ${err.code}, message: ${err.message}`);
      // ...
    }
  }
  ```
4. In the location change callback, call getAddressesFromLocation() to convert the coordinate information into the corresponding geographical location description.
  ```
  geoLocationManager.getAddressesFromLocation(reverseGeocodeRequest, async (err, data) => {
    if (data) {
      this.address = data[0]?.placeName || '';
      // ...
    } else {
      hilog.error(0x0000, TAG, `getAddressesFromLocation failed, code: ${err.code}, message: ${err.message}`);
      // ...
    }
  });
  ```
5. When location information is no longer needed, promptly close the continuous task, cancel the location change subscription, and delete the corresponding location request to reduce device power consumption.
  Sample code for closing a continuous task
  ```
  stopContinuousTask(): void {
    let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    if (!context) {
      return;
    }
    backgroundTaskManager.stopBackgroundRunning(context).then(() => {
      if (!this.isOnLocationChange) {
        this.offLocationChange();
      }
      hilog.info(0x0000, TAG, 'stopBackgroundRunning succeeded');
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, TAG, `stopBackgroundRunning failed, cause:  ${JSON.stringify(err)}`);
    });
  }
  ```
  Sample code for unsubscribing from location changes:
  ```
  offLocationChange(): void {
    try {
      geoLocationManager.off('locationChange', this.locationChange);
    } catch (err) {
      hilog.error(0x0000, TAG, `offLocationChange failed, code: ${err.code}, message: ${err.message}`);
    }
  }
  ```
6. View the effect of background location positioning.

**Figure 3**Obtaining location information continuously in the background 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/1HUcc5uyTjyTtAVy28XlGA/en-us_image_0000002795564776.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C474DCE9A99EEF0B96E9A7CC4C9ECE2921B54B7CB7EC9FF6E28FDE4C8CC006A)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/CkvNuPXOSG6Yvmt6idKblQ/en-us_image_0000002824004811.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=73C43C58D61BBDECD85659DA358BC7F5BB1642ECDA4F27269CDCC4EA27E752FE)

#### Historical Location Retrieval

When the device's network signal is weak or when system power consumption is a concern, you can first obtain the system's cached latest location, which is the most recent historical location information.

**How to Implement**

Location Kit uses [getLastLocation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetlastlocation) to obtain the latest location information cached in the system. If the parameter list of this API is empty, and the return value is the location information defined by [Location](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#location).

**How to Develop**

1. Apply for the required location permissions. For details, see Applying for Location Permissions or Application Permission Request.
2. Call getLastLocation() to obtain the latest location information cached in the system.
  ```
  let location = geoLocationManager.getLastLocation();
  ```
3. Call getAddressesFromLocation() to convert the coordinate information into the corresponding geographical location description.
  ```
  geoLocationManager.getAddressesFromLocation(reverseGeocodeRequest, async (err, data) => {
    if (data) {
      this.address = data[0]?.placeName || '';
      // ...
    } else {
      hilog.error(0x0000, TAG, `getAddressesFromLocation failed, code: ${err.code}, message: ${err.message}`);
      // ...
    }
  });
  ```
4. View the effect of historical location retrieval.
  **Figure 4**Obtaining the historical location information 
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/9VYthI_0TD2pkOJVfJXmfQ/en-us_image_0000002823964827.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E795B0BC03AD1A944102857552353FD5EA7C993F0EED2B88EF662D8A0AE71D3)

#### FAQs

#### Imprecise Location Positioning or Incorrect Location Information

**Symptom**

During location positioning, the location results obtained are inaccurate, or there are deviations when marking the location results on the map.

**Possible Cause**

- Incorrect location permission settings, such as setting the location permission to approximate location instead of precise location.
- Incorrect positioning policy settings, such as setting the policy to prioritize location speed (Bluetooth, base station, or WLAN positioning) rather than location accuracy (GNSS positioning).
- Marking location results on the map without coordinate rectification. HUAWEI Map Kit uses the GCJ02 coordinate system in the Chinese mainland, Hong Kong (China), and Macao (China), but the location results use the WGS84 coordinate system. If you directly mark the results on the map, the displayed position will deviate due to different coordinate values.

**Solution**

- Regarding incorrect location permission settings, request precise location permission ohos.permission.LOCATION and authorize access to precise location in the app.
- Regarding incorrect location policy settings, set the location policy to prioritize location accuracy and use the GNSS positioning method.
- If you use WGS84 coordinates to call Map Kit services in the Chinese mainland, Hong Kong (China), and Macao (China), first convert them to the GCJ02 coordinate system. See Coordinate Rectification for details.

#### Positioning Failed

**Symptom**

Location information cannot be obtained using the location function.

**Possible Cause**

- The system location switch is turned off.
- The network signal is poor, resulting in positioning timeout.
- The system does not cache the previous location information.

**Solution**

- Turn on the system location switch.
- Check whether the device is connected to the network, whether a SIM card is inserted, and whether the Wi-Fi function is enabled.
- Move to an open area and initiate positioning again.
- If no location information is cached in the system, call getCurrentLocation() to obtain the current location information.

#### Incorrect Cached Location Information

**Symptom**

After [getCurrentLocation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetcurrentlocation-2) is invoked to obtain the current location information and then [getLastLocation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetlastlocation) is invoked to obtain the cached location information, the obtained location information is inconsistent.

**Possible Cause**

All apps share the same cached location information in the system. It is possible that another app initiates location between two API calls, which leads to updating of the cached location information.

**Solution**

Compare the time when the location information is obtained and determine whether the cached location information has been updated.

#### Sample Code

- Location Service
