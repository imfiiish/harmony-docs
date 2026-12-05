---
title: "Development Guide for Device Interconnectivity in NDK"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/servicecollaboration-servicendk-guide
fileName: servicecollaboration-servicendk-guide
lang: en
section: "Guides and API references > Guides > System > Network > Service Collaboration Kit > Device Interconnectivity in NDK (C)"
updated: "2026-12-02 11:53:07"
---
# Development Guide for Device Interconnectivity in NDK

Device Interconnectivity enables cross-device invoking of camera, scanning, and gallery (images and videos) functions. For example, a TV, tablet, or PC/2-in-1 device can invoke the camera, scanning, and gallery functions of a phone. Since API version 6.1.0(23), a TV, phone, tablet, or PC/2-in-1 device can invoke a phone or tablet that supports photographing, scanning, and image and video selection from the gallery, as well as a PC/2-in-1 device that supports image and video selection from the gallery.

#### Use Cases

You can leverage this capability to implement device interconnectivity and enable the use of camera, scanning, and gallery functions of other devices.

#### Constraints

This capability can be used only when the following conditions are met:

- **Device constraints**
  - Local device: a TV, tablet, or PC/2-in-1 device running HarmonyOS 5 or later. Since API version 6.1.0(23), TVs, phones, tablets, and PCs/2-in-1 devices running HarmonyOS 5 or later are all supported.
  - Remote device: a phone or tablet running HarmonyOS 5 or later and supporting the camera function. Since API version 6.1.0(23), phones, tablets, and PCs/2-in-1 devices running HarmonyOS 5 or later are all supported.
- **Usage constraints**
  - The same HUAWEI ID is signed in on both devices.
  - Device Interconnectivity APIs can be called to invoke devices based on specific invoking policies: A TV or PC/2-in-1 device can invoke a tablet or phone, while a tablet can only invoke a phone; and since API version 6.1.0(23), a TV, phone, tablet, or PC/2-in-1 device can invoke a phone or tablet that supports photographing, scanning, and image and video selection from the gallery, as well as a PC/2-in-1 device that supports image and video selection from the gallery.
  - Wi-Fi and Bluetooth are enabled on both devices. To improve camera wake-up speed, it is recommended that the local and remote devices be connected to the same LAN whenever possible.

#### Service Process

1. Obtain the device-specific capability list by calling the [HMS_ServiceCollaboration_GetCollaborationDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_getcollaborationdeviceinfos) API.
2. Start the required capability of Device Interconnectivity by calling the [HMS_ServiceCollaboration_StartCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaboration) API.
3. Process the image returned by the remote device on the local device.

#### API Description

Please read the [API reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module) before developing a specific function.

| API | Description |
| --- | --- |
| [HMS_ServiceCollaboration_GetCollaborationDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_getcollaborationdeviceinfos) | Obtains the device-specific capability list. |
| [HMS_ServiceCollaboration_StartCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaboration) | Starts the required capability of Device Interconnectivity to send images to the local device. |
| [HMS_ServiceCollaboration_StopCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_stopcollaboration) | Stops the required capability of Device Interconnectivity. |
| [HMS_ServiceCollaboration_StartCollaborationV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaborationv2) | Starts the required capability of Device Interconnectivity to send images and videos to the local device. |

#### Development Procedure

1. Import the header file.
  ```
  #include "service_collaboration/service_collaboration_api.h"
  ```
2. Compile **CMakeLists.txt**.
  ```
  cmake_minimum_required(VERSION 3.4.1)
  project(MyApplication)
  
  set(NATIVERENDER_ROOT_PATH ${CMAKE_CURRENT_SOURCE_DIR})
  
  if(DEFINED PACKAGE_FIND_FILE)
      include(${PACKAGE_FIND_FILE})
  endif()
  
  include_directories(${NATIVERENDER_ROOT_PATH}
                      ${NATIVERENDER_ROOT_PATH}/include)
  link_directories(${HMOS_SDK_NATIVE}/sysroot/usr/lib/aarch64-linux-ohos)
  link_directories(${HMOS_SDK_NATIVE}/sysroot/usr/lib/aarch64-linux-ohos)
  
  add_library(entry SHARED napi_init.cpp)
  target_link_libraries(entry PUBLIC libservice_collaboration_ndk.z.so
  libace_napi.z.so)
  ```
3. Call APIs using the sample code as follows:
  1. Call the HMS_ServiceCollaboration_GetCollaborationDeviceInfos API to obtain the device-specific capability list, and pass the required ServiceCollaborationFilterType array to specify the capabilities. The API returns the information of devices that support the required capabilities. For each device, the return value includes the supported capability types (ServiceCollaborationFilterTypes) and the device type (deviceType).
  2. Create ServiceCollaborationCallback, which includes the event callback OnEventProc and image data callback OnDataCallbackProc. Create ServiceCollaboration_SelectInfo. In the sample code, the TAKE_PHOTO capability is passed and the first device in the list is selected.
  3. Pass ServiceCollaborationCallback and ServiceCollaboration_SelectInfo constructed in step 2 as input parameters to HMS_ServiceCollaboration_StartCollaboration. The remote device then starts the camera, and the user can take a photo with the device. The event and image data will be sent to the app through the callback created in step 2.
  ```
  static int32_t OnEventProc(ServiceCollaborationEventCode code, uint32_t extraCode)
  {
      return 0;
  }
  
  static int32_t OnDataCallbackProc(ServiceCollaborationEventCode code, ServiceCollaborationDataType dataType,
      uint32_t dataSize, char *data)
  {
      return 0;
  }
  
  static napi_value HCTS_HMS_ServiceCollaboration_TestDemo(napi_env env, napi_callback_info info)
  {
      int two = 2;
      int three = 3;
      int filter = 1;
      const int size = 3;
      int shouldCancel = 0;
  
      // Build the required capability of Device Interconnectivity and call HMS_ServiceCollaboration_GetCollaborationDeviceInfos to obtain device information.
      ServiceCollaborationFilterType serviceFilterTypes[size] = {TAKE_PHOTO, SCAN_DOCUMENT, IMAGE_PICKER};
      ServiceCollaboration_CollaborationDeviceInfoSets* sets = HMS_ServiceCollaboration_GetCollaborationDeviceInfos(
          3, serviceFilterTypes);
      // Build a callback.
      ServiceCollaboration_SelectInfo taskInfo = { TAKE_PHOTO, { 0 } };
      for (uint32_t i = 0; i < sets->size; i++) {
          ServiceCollaboration_CollaborationDeviceInfo *deviceInfo =
              (ServiceCollaboration_CollaborationDeviceInfo *)&(sets->deviceInfoSets[i]);
          if (filter == 1) {
              taskInfo.serviceFilterType = TAKE_PHOTO;
          }
          if (filter == two) {
              taskInfo.serviceFilterType = SCAN_DOCUMENT;
          }
          if (filter == three) {
              taskInfo.serviceFilterType = IMAGE_PICKER;
          }
          std::memcpy(taskInfo.deviceNetworkId, deviceInfo->deviceNetworkId,
              COLLABORATIONDEVICEINFO_DEVICENETWORKID_MAXLENGTH-1);
      }
      ServiceCollaborationCallback callback = {.OnEvent = OnEventProc, .OnDataCallback = OnDataCallbackProc};
      // Pass the photographing parameters and the callback, and call HMS_ServiceCollaboration_StartCollaboration.
      uint32_t id = HMS_ServiceCollaboration_StartCollaboration(&taskInfo, &callback);
      std::this_thread::sleep_for(std::chrono::seconds(three));
      int32_t ret = 0;
      if (shouldCancel) {
          // Call HMS_ServiceCollaboration_StopCollaboration to disable Device Interconnectivity after three seconds.
          ret = HMS_ServiceCollaboration_StopCollaboration(id);
      }
      napi_value code_napi_value;
      napi_create_double(env, ret, &code_napi_value);
      return code_napi_value;
  }
  ```
