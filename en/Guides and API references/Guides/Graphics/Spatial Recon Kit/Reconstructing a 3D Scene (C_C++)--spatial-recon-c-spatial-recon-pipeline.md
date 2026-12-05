---
title: "Reconstructing a 3D Scene (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/spatial-recon-c-spatial-recon-pipeline
fileName: spatial-recon-c-spatial-recon-pipeline
lang: en
section: "Guides and API references > Guides > Graphics > Spatial Recon Kit"
updated: "2026-12-02 11:47:06"
---
# Reconstructing a 3D Scene (C/C++)

#### Overview

Since version 6.1.0(23), Spatial Recon Kit supports 3D scene reconstruction through visual input. The following describes the steps for using this kit to reconstruct a 3D scene.

1. You need to input a series of images along with their corresponding information (intrinsic camera parameters and poses).
2. Use the input data to perform reconstruction.
3. If necessary, you can save the reconstruction result.

The data frames can be input repeatedly.

#### Inputting Data Frames

Spatial Recon Kit requires you to input a series of images along with their corresponding information (intrinsic camera parameters and poses). This kit supports the following two input formats:

1. Using the data structures defined by AR Engine
2. Assembling the data in accordance with the definition of HMS_SpatialRecon_DataFrame

To ensure the reconstruction effect and robustness, only images with a width of 1080 pixels and a height of 1440 pixels can be used for reconstruction, regardless of the input format. If an image with other dimensions is input, the result is undefined.

#### Inputting the Data Structure Defined by AR Engine for Reconstruction

When directly using the data frames of AR Engine, ensure that the computation result of AR Engine is updated before the data frames are input. First, create and configure an AR Engine session.

```
// Include the header file of AR Engine.
#include "ar/ar_engine_core.h"

// Execute the call and check its return value. A non-zero value (that is, a value other than ARENGINE_SUCCESS or SPATIAL_RECON_STATUS_SUCCESS) indicates a failure.
#ifndef DO_AND_CHECK
#define DO_AND_CHECK(call) \
    do { \
        auto ret = (call); \
        if (ret) { \
            LOGE("*** CHECK FAILED at %{public}s:%{public}d: %{public}s, ret=%{public}d", \
                 __FILE__, __LINE__, #call, ret); \
            abort(); \
        } \
    } while (false);
#endif

// AR Engine needs to be configured first.

// Create a new AREngine_ARSession session.
AREngine_ARSession *arSession = nullptr;

AREngine_ARFrame *arFrame = nullptr;

DO_AND_CHECK(HMS_AREngine_ARSession_Create(nullptr, nullptr, &arSession));
// Configure AREngine_ARSession.
AREngine_ARConfig *arConfig = nullptr;
DO_AND_CHECK(HMS_AREngine_ARConfig_Create(arSession, &arConfig));
// Set the preview screen dimensions.
// It is recommended to use images with width = 1080 and height = 1440.
DO_AND_CHECK(HMS_AREngine_ARConfig_SetPreviewSize(arSession, arConfig, 1080, 1440));
// Set the screen update mode.
DO_AND_CHECK(HMS_AREngine_ARConfig_SetUpdateMode(arSession, arConfig, ARENGINE_UPDATE_MODE_LATEST));
DO_AND_CHECK(HMS_AREngine_ARConfig_SetFocusMode(arSession, arConfig, ARENGINE_FOCUS_MODE_AUTO));
DO_AND_CHECK(HMS_AREngine_ARSession_Configure(arSession, arConfig));
HMS_AREngine_ARConfig_Destroy(arConfig);
// Create a new AREngine_ARFrame object.
DO_AND_CHECK(HMS_AREngine_ARFrame_Create(arSession, &arFrame));
```

After creating an AR Engine session, update the computation result of AR Engine once before pushing any data frames.

```
// Update the computation result of AR Engine.
AREngine_ARStatus arRet = HMS_AREngine_ARSession_Update(arSession, arFrame);

// If more data frames need to be pushed, update the AR Engine's output before pushing each frame.
while (hasMoreFrames) {
    // Update the computation result of AR Engine.
    DO_AND_CHECK(HMS_AREngine_ARSession_Update(arSession, arFrame));
    // Input the data frames.
    DO_AND_CHECK(HMS_SpatialRecon_PushARFrame(spatialReconSession, arSession, arFrame));
}

// Destroy the AR Engine resources when no more data frames need to be pushed.
HMS_AREngine_ARFrame_Destroy(arFrame);
HMS_AREngine_ARSession_Destroy(arSession);
```

#### Performing Reconstruction Based on the Data Structure Defined by Spatial Recon Kit

You can also manually customize configurations in accordance with the definition of the [HMS_SpatialRecon_DataFrame](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatialrecon-hms-spatialrecon-dataframe) structure.

```
#ifndef DO_AND_CHECK
#define DO_AND_CHECK(call) \
    do { \
        auto ret = (call); \
        if (ret) { \
            LOGE("*** CHECK FAILED at %{public}s:%{public}d: %{public}s, ret=%{public}d", \
                 __FILE__, __LINE__, #call, ret); \
            abort(); \
        } \
    } while (false);
#endif

HMS_SpatialRecon_DataFrame inputFrame;

inputFrame.focalX = usrFocalX;
inputFrame.focalY = usrFocalY;
inputFrame.principalX = usrPrincipalX;
inputFrame.principalY = usrPrincipalY;
inputFrame.imageWidth = usrWidth;
inputFrame.imageHeight = usrHeight;

//... Assemble other fields.

// Only the RGB format is supported.
inputFrame.format = SPATIAL_RECON_IMAGEDATA_FORMAT_RGB;
inputFrame.imageData = rgbData;

DO_AND_CHECK(HMS_SpatialRecon_PushFrame(reconSession, &inputFrame));
```

When calling **HMS_SpatialRecon_PushFrame** and **HMS_SpatialRecon_PushARFrame**, ensure that the input data is valid. Otherwise, **SPATIAL_RECON_STATUS_FAILED** will be returned.

When **HMS_SpatialRecon_PushFrame** or **HMS_SpatialRecon_PushARFrame** is called, the system automatically selects and saves keyframes for subsequent reconstruction.

#### Performing Reconstruction with Spatial Recon Kit's Capabilities

After acquiring the required inputs, you can call the [HMS_SpatialRecon_StartSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_startsession) function to initiate the reconstruction.

Depending on whether the app is currently running in the foreground, you must use [HMS_SpatialRecon_SetRunningMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_setrunningmode) after each call of [HMS_SpatialRecon_StartSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_startsession) to specify the corresponding running mode. This allows the operating system to allocate computing resources more efficiently. Due to the high performance overhead of spatial reconstruction, Spatial Recon Kit currently guarantees an optimal user experience only on flagship chips (Kirin 9020/9030S/9030/9030 Pro and later), which are the recommended hardware platforms. On other chipsets, even if this API indicates that spatial reconstruction tasks are supported, Spatial Recon Kit does not guarantee the reconstruction efficiency or quality.

Failure to set this flag correctly may result in performance degradation or increased power consumption.

Because the reconstruction process consumes a significant amount of system resources, Spatial Recon Kit supports only one session performing reconstruction at any given time. Running multiple reconstruction sessions concurrently will result in undefined behavior.

```
#ifndef DO_AND_CHECK
#define DO_AND_CHECK(call) \
    do { \
        auto ret = (call); \
        if (ret) { \
            LOGE("*** CHECK FAILED at %{public}s:%{public}d: %{public}s, ret=%{public}d", \
                 __FILE__, __LINE__, #call, ret); \
            abort(); \
        } \
    } while (false);
#endif

auto noCaptureFinishedCB = [](HMS_SpatialReconStatus status) {
   // Place the tasks to be executed by the callback here, such as logging information or calling other callbacks.
   return;
};

HMS_SpatialRecon_ModelWriteInfo info;
// ... Assemble the corresponding configurations required for saving.
info.modelFormat = SPATIAL_RECON_OUTPUT_FORMAT_MP4;

DO_AND_CHECK(HMS_SpatialRecon_StartSession(spatialReconSession,
   &info, noCaptureFinishedCB)); // If writeInfo is not empty, the reconstruction result will be automatically saved when the reconstruction is complete.

// Update the running mode. If the app is running in the foreground, set the running mode to the foreground mode. Otherwise, set the running mode to the background mode.
DO_AND_CHECK(HMS_SpatialRecon_SetRunningMode(spatialReconSession, SPATIAL_RECON_RUNNING_FOREGROUND_MODE));

// Obtain the current progress as required.
float progress = 0.0f;
DO_AND_CHECK(HMS_SpatialRecon_GetProgress(spatialReconSession, &progress, NULL));
```

#### Pausing and Resuming the Reconstruction Process

Spatial Recon Kit supports pausing and resuming the reconstruction process at any time. Since spatial reconstruction consumes a significant amount of system resources, it is recommended that you provide a toggle switch in the app, allowing users to control when to pause and resume.

Due to the heavy computational load of spatial reconstruction, it is strongly advised that you subscribe to the thermal common event **COMMON_EVENT_THERMAL_LEVEL_CHANGED** via the HMS common event API. When excessive device temperature is detected, the reconstruction should be automatically paused and the user notified, preventing lags caused by overheating and ensuring a smooth user experience.

Spatial Recon Kit provides corresponding APIs for these actions. After initiating the reconstruction by calling [HMS_SpatialRecon_StartSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_startsession), you can pause the process by calling [HMS_SpatialRecon_PauseSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_pausesession) and resume it by calling [HMS_SpatialRecon_ResumeSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_resumesession).

```
#ifndef DO_AND_CHECK
#define DO_AND_CHECK(call) \
    do { \
        auto ret = (call); \
        if (ret) { \
            LOGE("*** CHECK FAILED at %{public}s:%{public}d: %{public}s, ret=%{public}d", \
                 __FILE__, __LINE__, #call, ret); \
            abort(); \
        } \
    } while (false);
#endif

// Pause the session.
DO_AND_CHECK(HMS_SpatialRecon_PauseSession(spatialReconSession));

// Resume the session.
DO_AND_CHECK(HMS_SpatialRecon_ResumeSession(spatialReconSession));
```

#### Saving the Reconstruction Result

When the [HMS_SpatialRecon_StartSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_startsession) function is called, if the passed **writeInfo** is not empty, the result will be automatically saved upon completion based on the configurations specified in **writeInfo**. If the passed **writeInfo** is empty, you can manually save the result after the reconstruction finishes.

```
#ifndef DO_AND_CHECK
#define DO_AND_CHECK(call) \
    do { \
        auto ret = (call); \
        if (ret) { \
            LOGE("*** CHECK FAILED at %{public}s:%{public}d: %{public}s, ret=%{public}d", \
                 __FILE__, __LINE__, #call, ret); \
            abort(); \
        } \
    } while (false);
#endif

HMS_SpatialRecon_ModelWriteInfo info;

DO_AND_CHECK(HMS_SpatialRecon_SaveResultToFile(spatialReconSession,
&info, NULL)); // Save the reconstruction result to a file.
```

Because saving an MP4 file heavily consumes system rendering and encoding/decoding resources, Spatial Recon Kit only supports one session saving an MP4 at any given time. Running multiple sessions to save MP4 files concurrently will result in undefined behavior.

#### Registering a Callback Function That Supports Additional Data Input

Starting from version 26.0.0, Spatial Recon Kit supports the **HMS_SpatialReconNGCallbackFunc** callback function, which allows you to receive additional data for your own use.

```
typedef void (*HMS_SpatialReconNGCallbackFunc)(HMS_SpatialReconStatus, void*); // HMS_SpatialReconNGCallbackFunc type definition
```

Starting from version 26.0.0, this kit provides the **HMS_SpatialRecon_RegisterNGCallbackFunc** function, which allows you to register an **HMS_SpatialReconNGCallbackFunc** callback to receive notifications when a reconstruction or save operation is completed. The following points apply to when the callback takes effect:

1. You are responsible for ensuring that the callback entry address is valid. To register a callback function, pass a valid function pointer whose type matches the callback function. To unregister the callback function, pass **nullptr**.
2. Before calling [HMS_SpatialRecon_StartSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_startsession) to submit a reconstruction task, [HMS_SpatialRecon_RegisterNGCallbackFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_registerngcallbackfunc) only affects the callback behavior after the reconstruction task is complete. You can register, update, or unregister the callback at any time before calling [HMS_SpatialRecon_StartSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_startsession). At this stage, callbacks for model saving after reconstruction cannot be configured.
3. After calling [HMS_SpatialRecon_StartSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_startsession) to submit a reconstruction task, [HMS_SpatialRecon_RegisterNGCallbackFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_registerngcallbackfunc) only affects the callback behavior after the save task is complete. You can register, update, or unregister the callback at any time before calling [HMS_SpatialRecon_StartSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h#hms_spatialrecon_startsession). However, even if the reconstruction has not yet finished, changes made at this stage do not affect the callback behavior for reconstruction completion.

```
HMS_SpatialReconStatus HMS_SpatialRecon_RegisterNGCallbackFunc(HMS_SpatialRecon_Session*
    spatialReconSession, HMS_SpatialReconNGCallbackFunc onTaskFinished, void* data);
```

When an NG callback is registered, Spatial Recon Kit stores the data pointer. When the NG callback is called, the stored pointer is passed to the callback as an input parameter.

Note: Other than storing the pointer and passing it to the callback as an input parameter, Spatial Recon Kit does not perform any operations on the data pointer and cannot guarantee its safety during callback execution. You are responsible for ensuring that the data pointer is managed safely and used correctly.

```
#include <map>
#include <hilog/log.h>

// Logging domain ID. Use #ifndef to prevent conflicts with the default definition in the hilog header file.
#ifndef LOG_DOMAIN
#define LOG_DOMAIN 0xF811
#endif

#ifndef LOGI
#define LOGI(...) ((void)OH_LOG_Print(LOG_APP, LOG_INFO, LOG_DOMAIN, "[SpatialReconKitSample][C]", __VA_ARGS__))
#endif

#ifndef LOGE
#define LOGE(...) ((void)OH_LOG_Print(LOG_APP, LOG_ERROR, LOG_DOMAIN, "[SpatialReconKitSample][C]", __VA_ARGS__))
#endif

#ifndef DO_AND_CHECK
#define DO_AND_CHECK(call) \
    do { \
        auto ret = (call); \
        if (ret) { \
            LOGE("*** CHECK FAILED at %{public}s:%{public}d: %{public}s, ret=%{public}d", \
                 __FILE__, __LINE__, #call, ret); \
            abort(); \
        } \
    } while (false);
#endif

// ----------------- Initialization --------------------.
std::map<HMS_SpatialRecon_Session*, HMS_SpatialReconStatus> sessionStatsMap = {};

auto it = sessionStatsMap.find(spatialReconSession);
if (it == sessionStatsMap.end()) {
    sessionStatsMap[spatialReconSession] = SPATIAL_RECON_STATUS_STAGE_BUILDING;
}

auto callbackWithData = [](HMS_SpatialReconStatus status, void* data) {
    // Write the status code to the memory location pointed to by data.
    auto statusPtr = reinterpret_cast<HMS_SpatialReconStatus*>(data);
    *statusPtr = status;
    return;
};

// -------------------Reconstruction--------------------
// Register the callback function before starting reconstruction.
auto& sessionStatus = sessionStatsMap[spatialReconSession];
HMS_SpatialReconStatus* statusPtr = &sessionStatus;

HMS_SpatialReconStage sessionStage = SPATIAL_RECON_STAGE_BUILDING;

// If the stage is INIT, the callback registered here will be called when the reconstruction task is complete.
float progress = 0.f;
DO_AND_CHECK(HMS_SpatialRecon_GetProgress(spatialReconSession, &progress, &sessionStage));

if (sessionStage != SPATIAL_RECON_STAGE_INIT) {
    LOGE("Registering finish reconstruction callback when not at initialzied");
}

DO_AND_CHECK(HMS_SpatialRecon_RegisterNGCallbackFunc(spatialReconSession, callbackWithData, statusPtr));

DO_AND_CHECK(HMS_SpatialRecon_StartSession(spatialReconSession,
   nullptr, nullptr)); // After an NG callback is registered, the legacy callback is overridden. Therefore, the legacy callback does not need to be registered here.

// ----------------Save--------------------
// If the stage is FINISHED, the callback registered here will be called when the save task is complete.

DO_AND_CHECK(HMS_SpatialRecon_GetProgress(spatialReconSession, &progress, &sessionStage));

if (sessionStage != SPATIAL_RECON_STAGE_FINISHED) {
    LOGE("Registering finish saving callback when not at finished");
}

DO_AND_CHECK(HMS_SpatialRecon_RegisterNGCallbackFunc(spatialReconSession, callbackWithData, statusPtr));

HMS_SpatialRecon_ModelWriteInfo info;
// ... Assemble the corresponding configurations required for saving. You can save the output as a PLY (point cloud) file or an MP4 camera-path video as needed.
info.modelFormat = SPATIAL_RECON_OUTPUT_FORMAT_MP4;

DO_AND_CHECK(HMS_SpatialRecon_SaveResultToFile(spatialReconSession,
    &info, NULL)); // Since the new callback has already been registered, the legacy callback does not need to be registered.
```
