---
title: "Managing Spatial Recon Kit Sessions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/spatial-recon-c-spatial-recon-session
fileName: spatial-recon-c-spatial-recon-session
lang: en
section: "Guides and API references > Guides > Graphics > Spatial Recon Kit"
updated: "2026-12-02 11:47:07"
---
# Managing Spatial Recon Kit Sessions

#### Overview

From version 6.1.0(23) onwards, any app that needs to use the spatial reconstruction capability must create a session [HMS_SpatialRecon_Session](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatialrecon-hms-spatialrecon-session) to manage the system status of Spatial Recon Kit. The session needs to be created by the app developer using the APIs provided by this kit, and manually destroyed using the APIs provided by this kit after related tasks are complete.

The space reconstruction capability consumes a large number of system resources. Therefore, not all devices support reconstruction. You are advised to use the [HMS_SpatialRecon_IsSupport](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_issupport) API to check whether the current device supports this feature.

#### Checking Whether a Device Supports Reconstruction

1. Include the header file.
  ```
  #include "spatial/spatial_recon_interface.h"
  ```
2. Call the API and determine whether the current device supports this feature based on the return value.
  ```
  HMS_SpatialReconStatus ret = HMS_SpatialRecon_IsSupport(SPATIAL_RECON_MODEL_TYPE_GS);
  ```
  If the current device supports this feature, **SPATIAL_RECON_STATUS_SUCCESS** will be returned. Otherwise, **SPATIAL_RECON_STATUS_DEVICE_NOT_SUPPORT** will be returned.

#### Integrating Spatial Recon Kit

1. Include the header file.
  ```
  #include "spatial/spatial_recon_interface.h"
  ```
2. Configure the **CMakeLists.txt** file.
  ```
  find_library(
      # Sets the name of the path variable.
      spatialrecon-lib
      # Specifies the name of the NDK library that
      # you want CMake to locate.
      libspatial_recon_ndk.z.so
  )
  
  target_link_libraries(entry PUBLIC
      ${spatialrecon-lib}
  )
  ```

#### Creating a Spatial Recon Kit Session

When you need to use spatial reconstruction capabilities, call the [HMS_SpatialRecon_CreateSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_createsession) function to create a Spatial Recon Kit session.

During creation, you must specify a working directory to store necessary data generated during the reconstruction process. This working directory must already exist and must be a subdirectory of the app's internal file directory.

```
HMS_SpatialRecon_Session* spatialReconSession = nullptr;

const char* workPath = "/data/storage/el1/base/spatial_recon_files/"; // Specify the working directory as a subdirectory of /data/storage/el[1-5]/base/. You can select different encryption levels based on specific requirements.

HMS_SpatialReconStatus ret = HMS_SpatialRecon_CreateSession(SPATIAL_RECON_MODEL_TYPE_GS, workPath, &spatialReconSession);
```

If the session is created successfully, **SPATIAL_RECON_STATUS_SUCCESS** will be returned. Otherwise, **SPATIAL_RECON_STATUS_FAILED** will be returned.

#### Destroying a Spatial Recon Kit Session

After all related tasks within the spatial reconstruction session are completed, you can call the [HMS_SpatialRecon_DestroySession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_destroysession) function to destroy the current Spatial Recon Kit session.

Similar to the behavior of raw pointers in C/C++, Spatial Recon Kit does not guarantee concurrency for the session. Make sure that all session-related tasks have fully completed before destroying the session.

```
HMS_SpatialRecon_DestroySession(spatialReconSession);
spatialReconSession = nullptr;
```

Note that requesting destruction while a session is still executing a task (such as reconstruction or saving) will lead to undefined behavior. Once this function is called to destroy the session, no further operations should be performed on this session; otherwise, the results are undefined.
