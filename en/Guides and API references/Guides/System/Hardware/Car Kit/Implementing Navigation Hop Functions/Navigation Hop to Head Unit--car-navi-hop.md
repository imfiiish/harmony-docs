---
title: "Navigation Hop to Head Unit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/car-navi-hop
fileName: car-navi-hop
lang: en
section: "Guides and API references > Guides > System > Hardware > Car Kit > Implementing Navigation Hop Functions"
updated: "2026-12-02 11:53:00"
---
# Navigation Hop to Head Unit

#### Use Cases

Navigation data can be transferred to the head unit in the following common scenarios:

- Tap for navigation hop: When a user is on a specific map screen (location selection, route planning, or driving navigation) on their phone, tapping the phone against a specified area on the vehicle's central display will transfer navigation data from the phone to the head unit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/oX3z_MHUQi6ORcaBqq3BTg/en-us_image_0000002800109910.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8D31F6C296E40531CB4514F858FC542E037499D29BBFBC04C8182E840226F0E)
- Auto navigation hop upon vehicle entry: When a user enters the vehicle after initiating driving navigation on their phone's map app, navigation data will be automatically transferred from the phone to the head unit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/QOX5Xw6vTpmRdsklA9O-tQ/en-us_image_0000002828549805.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=F018D44998E167E3B5A2E7B70ABBAFA64D374AB684504B141CAA96AF74578E79)
- In-vehicle auto navigation hop: When a user is in the vehicle and initiates driving navigation on their phone's map app, navigation data will be automatically transferred from the phone to the head unit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/VR3GzPW6QK6Px0ilyAyLaA/en-us_image_0000002828669733.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FF6E5A0A4A39F960C2570772C874EFF6F6BCAFE5A004155DBF42E22EB0D496B)

#### API Description

The following table describes the APIs used for navigation data transfer to the head unit.

| API | Description |
| --- | --- |
| [registerSystemNavigationListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/car-navigationinfomgr#registersystemnavigationlistener) | Registers a listener for system navigation information and commands. |
| [on('smartMobilityEvent')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/car-smartmobilitycommon#onsmartmobilityevent) | Registers a smart mobility service event listener. |
| [updateNavigationStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/car-navigationinfomgr#updatenavigationstatus) | Sets the navigation status, including the map status, navigation type, destination, waypoints, route, and theme. |
| [unregisterSystemNavigationListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/car-navigationinfomgr#unregistersystemnavigationlistener) | Unregisters a listener for system navigation information and commands. |
| [off('smartMobilityEvent')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/car-smartmobilitycommon#offsmartmobilityevent) | Unregisters a smart mobility service event listener. |

#### SmartMobilityEvent Event Name Description

The following table describes the value of **eventName** in **SmartMobilityEvent**.

| Event Name | Description |
| --- | --- |
| hopSucceeded | Hop success event. |

#### Development Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/kT61aDyIQ5OKhzP0WiSbXA/en-us_image_0000002800269848.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEF750864F8E6681BF0B59F19D0839FE0EB5CE079E370B339F008B58E82D3324)

#### Development Procedure

1. Configure the capabilities.
  For details, please refer to [Configuring Capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/car-preparations#configuring-capabilities). In the scenario of navigation hop to the head unit, set **name** in the metadata to **carHopCapability**. Set **value** according to the service scenarios.
  - Tap for navigation hop: Set value to carHopNavi.
  - Auto navigation hop upon vehicle entry: Set value to getOnCarNavi.
  - In-vehicle auto navigation hop: Set value to insideCarNavi.
2. Import required modules.
  ```
  import { smartMobilityCommon } from '@kit.CarKit';
  import { navigationInfoMgr } from '@kit.CarKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
3. Listen to system navigation information and commands.
  Since version 5.1.0(18), the **searchPOI** command is added to search for POI information.
  Register a listener for system navigation information and commands when the map app is opened. This listener enables the map app to receive system commands (for example, stop navigation) and execute corresponding service logic.
  ```
  // Implement the **SystemNavigationListener** API.
  class Listener implements navigationInfoMgr.SystemNavigationListener {
    // Implement the **onQueryNavigationInfo** method.
    onQueryNavigationInfo(query: navigationInfoMgr.QueryType,
      args: Record<string, Object>): Promise<navigationInfoMgr.ResultData> {
      // Return navigation information to the system.
      return new Promise(resolve => {
        let ret: navigationInfoMgr.ResultData = {
          code: 1001,
          message: 'message test1',
          data: args
        };
        resolve(ret);
      });
    }
  
    // Implement the **onReceiveNavigationCmd** method.
    onReceiveNavigationCmd(command: navigationInfoMgr.CommandType,
      args: Record<string, Object>): Promise<navigationInfoMgr.ResultData> {
      // Receive and process system navigation commands.
      return new Promise(resolve => {
        let ret: navigationInfoMgr.ResultData = {
          code: 1002,
          message: 'message test2',
          data: args
        };
        resolve(ret);
      });
    }
  }
  
  try {
    // Obtain the NavigationController instance.
    let navInfoController: navigationInfoMgr.NavigationController = navigationInfoMgr.getNavigationController();
    // Register a listener for system navigation information and commands.
    navInfoController.registerSystemNavigationListener(new Listener());
    // ...
  } catch (e) {
    // Obtain the error code for an API call exception and handle the exception.
    hilog.error(0x0000, 'testTag', `register system navigation listener error, error code: ${e?.code}`);
  }
  ```
4. (Optional) Listen to smart mobility service events.
  Register a smart mobility service event listener for the map app to receive event notifications (such as a hop success event) from the smart mobility service and execute corresponding service logic.
  ```
  // Event callback function of the smart mobility service.
  const callBack = (event: smartMobilityCommon.SmartMobilityEvent) => {
    hilog.info(0x0000, 'testTag', `Received smart mobility event: ${event}`);
    if (event.eventName === 'hopSucceeded' && event.type === smartMobilityCommon.SmartMobilityType.CAR_HOP) {
      // The map app processes a hop success event (such as exiting navigation).
      // ...
    }
    // ...
  };
  
  try {
    // Service type.
    let types: smartMobilityCommon.SmartMobilityType[] = [smartMobilityCommon.SmartMobilityType.CAR_HOP];
    // Obtain the SmartMobilityAwareness instance.
    let awareness: smartMobilityCommon.SmartMobilityAwareness = smartMobilityCommon.getSmartMobilityAwareness();
    // Register a smart mobility service event listener.
    awareness.on('smartMobilityEvent', types, callBack);
    // ...
  } catch (e) {
    // Obtain the error code for an API call exception and handle the exception.
    hilog.error(0x0000, 'testTag', `register smart mobility event listener error, error code: ${e?.code}`);
  }
  ```
5. Set the system navigation status.
  Each time when a user selects a destination or waypoint on the map or changes the navigation information, the map app needs to set the navigation status and save the latest navigation status to Car Kit. The system then transfers the latest navigation status data to the head unit.
  ```
  // Set the destination.
  let location: navigationInfoMgr.Location = {
    name: 'location',
    coordType: navigationInfoMgr.LocationCoordType.GCJ02,
    longitude: 0.000000000000001,
    latitude: 1.000000000000001,
    altitude: 2.000000000000001
  };
  // (Optional) Set waypoints.
  let passPoint0: navigationInfoMgr.Location = {
    name: 'passPoint0',
    coordType: navigationInfoMgr.LocationCoordType.GCJ02,
    longitude: 29.53851890563965,
    latitude: 16.50643920898438,
    altitude: 3.00015949516846
  };
  let passPoint1: navigationInfoMgr.Location = {
    name: 'passPoint1',
    coordType: navigationInfoMgr.LocationCoordType.WGS84,
    longitude: 4.4445874651238,
    latitude: 5.55565329843751,
    altitude: 6.66641578943265
  };
  // Set the navigation status attributes.
  let navigationStatus: navigationInfoMgr.NavigationStatus = {
    status: navigationInfoMgr.MapStatus.NAVIGATION,
    naviType: navigationInfoMgr.NaviType.DRIVING,
    destLocation: location,
    passPoint: [passPoint0, passPoint1],
    routeIndex: 101,
    customData: 'customData',
    routePreference: [
      navigationInfoMgr.RoutePreference.TIME_FIRST,
      navigationInfoMgr.RoutePreference.MAIN_ROAD_FIRST
    ],
    theme: navigationInfoMgr.ThemeType.LIGHT
  };
  
  try {
    // Obtain NavigationController.
    let navInfoController: navigationInfoMgr.NavigationController = navigationInfoMgr.getNavigationController();
    navInfoController.updateNavigationStatus(navigationStatus);
    // ...
  } catch (e) {
    // Obtain the error code for an API call exception and handle the exception.
    hilog.error(0x0000, 'testTag', `update navigation status error, error code: ${e?.code}`);
  }
  ```
6. Cancel the listening.
  When exiting, the map app needs to unregister listeners to reduce unnecessary system resource consumption.
  Unregister the listener for system navigation information and commands.
  ```
  try {
    // Obtain the NavigationController instance.
    let navInfoController: navigationInfoMgr.NavigationController = navigationInfoMgr.getNavigationController();
    // Unregister the listener for system navigation information and commands.
    navInfoController.unregisterSystemNavigationListener();
    // ...
  } catch (e) {
    // Obtain the error code for an API call exception and handle the exception.
    hilog.error(0x0000, 'testTag', `unregister system navigation listener error, error code: ${e?.code}`);
  }
  ```
  Unregister the smart mobility service event listener. You can use either of the following methods:
  **Method 1**: **Do not pass the optional callback parameter. Then, all callbacks under the given type will be unregistered.**
  Sample code:
  ```
  try {
    // Service type.
    let types: smartMobilityCommon.SmartMobilityType[] = [smartMobilityCommon.SmartMobilityType.CAR_HOP];
    // Obtain the SmartMobilityAwareness instance.
    let awareness: smartMobilityCommon.SmartMobilityAwareness = smartMobilityCommon.getSmartMobilityAwareness();
    // Unregister the smart mobility service event listener.
    awareness.off('smartMobilityEvent', types);
    // ...
  } catch (e) {
    // Obtain the error code for an API call exception and handle the exception.
    hilog.error(0x0000, 'testTag', `unregister smart mobility event listener error, error code: ${e?.code}`);
  }
  ```
  **Method 2**: **Pass the optional callback parameter. Then, only the specified callback will be unregistered.**
  Sample code:
  ```
  try {
    // Service type.
    let types: smartMobilityCommon.SmartMobilityType[] = [smartMobilityCommon.SmartMobilityType.CAR_HOP];
    // Obtain the SmartMobilityAwareness instance.
    let awareness: smartMobilityCommon.SmartMobilityAwareness = smartMobilityCommon.getSmartMobilityAwareness();
    // Unregister the smart mobility service event listener. The callback is the one defined in step 4.
    awareness.off('smartMobilityEvent', types, callBack);
  } catch (e) {
    // Obtain the error code for an API call exception and handle the exception.
    hilog.error(0x0000, 'testTag', `unregister smart mobility event listener error, error code: ${e?.code}`);
  }
  ```
