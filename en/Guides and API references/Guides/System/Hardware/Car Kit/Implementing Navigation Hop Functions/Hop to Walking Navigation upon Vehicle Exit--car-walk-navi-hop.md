---
title: "Hop to Walking Navigation upon Vehicle Exit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/car-walk-navi-hop
fileName: car-walk-navi-hop
lang: en
section: "Guides and API references > Guides > System > Hardware > Car Kit > Implementing Navigation Hop Functions"
updated: "2026-12-02 11:53:13"
---
# Hop to Walking Navigation upon Vehicle Exit

Navigation data can be transferred from a specified map app on the head unit to a user's phone for walking navigation.

#### Use Cases

Hop to walking navigation upon vehicle exit: Before a user exits the vehicle, the navigation on the head unit's map app has not yet ended. After the user exits the vehicle, the navigation data on the head unit can be transferred to the phone to initiate walking navigation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/vy1FBBCfTWues5kfratI0Q/en-us_image_0000002828549807.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C09E80F65E8309EA8A8507FDB5D18E99CAD30EAD5EC0E1D5818E849353595DF)

#### API Description

| API | Description |
| --- | --- |
| [registerSystemNavigationListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/car-navigationinfomgr#registersystemnavigationlistener) | Registers a listener for system navigation information and commands. |
| [unregisterSystemNavigationListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/car-navigationinfomgr#unregistersystemnavigationlistener) | Unregisters a listener for system navigation information and commands. |

#### Development Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/7E0eGeN-T5--8JAkDrnmLQ/en-us_image_0000002828669735.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=C46681D9C6099516FB04855646B026C70D708D12581A0E8CD982D2E8E284A316)

#### Development Procedure

1. Configure the capabilities.
  For details, please refer to [Configuring Capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/car-preparations#configuring-capabilities). In the scenario of hop to walking navigation upon vehicle exit, set **name** in the metadata to **carHopCapability** and **value** to **getOffCarNavi**. The sample code is as follows:
  ```
  "metadata": [
    {
      "name": "carHopCapability",
      "value": "getOffCarNavi"
    }
  ]
  ```
2. Import required modules.
  ```
  import { navigationInfoMgr } from '@kit.CarKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
3. Listen to system navigation information and commands.
  Register a listener for system navigation information and commands so that the map app can receive system commands. After the user exits the vehicle, the system sends the **START_NAVIGATION** command to the map app. The map app can start the walking navigation task after receiving the command.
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
      if (command === navigationInfoMgr.CommandType.START_NAVIGATION) {
        // The map app processes the logic of automatically initiating walking navigation after the user gets off the vehicle.
        if (args !== undefined && args !== null) {
          // Obtain the navigation type.
          let naviType: navigationInfoMgr.NaviType = args['naviType'] as navigationInfoMgr.NaviType;
          // The navigation type is walking.
          if (naviType === navigationInfoMgr.NaviType.WALKING) {
            let destPoi: string = args['destPoi'] as string;
            // Obtain the destination name.
            let destLocationName: string = args['destName'] as string;
            // Obtain the destination latitude.
            let destLatitude: string = destPoi?.split(',')[0].toString();
            // Obtain the destination longitude.
            let destLongitude: string = destPoi?.split(',')[1].toString();
            // Initiate walking navigation based on destLocationName, destLatitude, and destLongitude.
            // ...
          }
        }
      }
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
    hilog.error(0x0000, 'testTag', `register system navigation listener, error code: ${e?.code}`);
  }
  ```
4. Cancel the listening.
  When exiting, the map app needs to unregister the listener to reduce unnecessary system resource consumption.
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
