---
title: "Pressure Management (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-camera-system-pressure
fileName: native-camera-system-pressure
lang: en
section: "Guides and API references > Guides > Media > Camera Kit > Fundamental Capabilities for Camera Application Development (C/C++)"
updated: "2026-12-02 11:47:47"
---
# Pressure Management (C/C++)

Starting from API version 20, the camera framework supports monitoring of system pressure levels.

In scenarios requiring prolonged camera usage (such as live streaming), applications can dynamically adjust image quality parameters (such as the frame rate or resolution) based on system pressure level changes. This helps balance power consumption, heat generation, and system load, ensuring stable and extended camera functionality.

#### Status Listening

To monitor system pressure status changes, register the [OH_CaptureSession_OnSystemPressureLevelChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-capture-session-h#oh_capturesession_onsystempressurelevelchange) callback.

When the system pressure level changes, the callback returns the **Camera_SystemPressureLevel** parameter.

For details about this parameter, see [Camera_SystemPressureLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_systempressurelevel).

```
void SystemPressureLevelChangeCallback(Camera_CaptureSession *captureSession,
    Camera_SystemPressureLevel systemPressureLevel)
{
    OH_LOG_INFO(LOG_APP, "SystemPressureLevelChangeCallback level: %{public}d", systemPressureLevel);
}

Camera_ErrorCode NDKCamera::RegisterSystemPressureCallback()
{
    Camera_ErrorCode ret = OH_CaptureSession_RegisterSystemPressureLevelChangeCallback(
        captureSession_, SystemPressureLevelChangeCallback);
    if (ret != CAMERA_OK) {
        OH_LOG_ERROR(LOG_APP,
            "OH_CaptureSession_RegisterSystemPressureLevelChangeCallback failed.");
    }
    return ret;
}
```
