---
title: "Integrating the Global Color Picker"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pen-image-feature-picker-c
fileName: pen-image-feature-picker-c
lang: en
section: "Guides and API references > Guides > System > Hardware > Pen Kit > Handwriting Feature Development (C/C++)"
updated: "2026-12-02 11:53:00"
---
# Integrating the Global Color Picker

After the global color picker is integrated, you can use your finger or stylus to pick up an onscreen color after you lift the finger or stylus. The image information corresponding to the color value is generated.

#### Use Case

Uses the global color picker in the app. The effect is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/Gnc0l1kOQmuMiKclP8L4_A/en-us_image_0000002800269858.png?HW-CC-KV=V1&HW-CC-Date=20261205T130442Z&HW-CC-Expire=31536000000&HW-CC-Sign=8338B101A4406040F0B77BF95C42CD905D42F0C4AEC90D121C3E6BB7EC46FC7D)

The color value and color gamut of the selected position on the screen can be obtained.

#### Constraints

The global color picker capability supports tablets and PCs/2-in-1 devices. Starting from version 5.1.1(19), phones (only some models) are also supported.

#### API Description

| API | Description |
| --- | --- |
| int32_t [HMS_GCP_StartColorPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker-c#hms_gcp_startcolorpicker) (int32_t initialPosX, int32_t initialPosY, [HMS_GCP_OnResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker-c#hms_gcp_onresult) onResultCallback, void *userData) | Starts the color picker. The color value is not displayed when the color picker is moved. |
| int32_t [HMS_GCP_StartColorPickerWithColorValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker-c#hms_gcp_startcolorpickerwithcolorvalue) (int32_t initialPosX, int32_t initialPosY, [HMS_GCP_OnResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker-c#hms_gcp_onresult) onResultCallback, void *userData) | Starts the color picker. The color value is displayed when the color picker is moved. |

#### Development Procedure

#### Linking the Dynamic Library in the CMake Script

```
target_link_libraries(entry PUBLIC libace_napi.z.so libcolorpicker_ndk.z.so  libhilog_ndk.z.so)
```

#### Modules to Import

```
#include "color_picker/native_gcp_api.h"
#include "hilog/log.h"
```

#### Sample Code

**native_gcp_api.h** provides two methods, **HMS_GCP_StartColorPicker()** and **HMS_GCP_StartColorPickerWithColorValue()**, to start the global color picker feature.

Call **HMS_GCP_StartColorPicker()** to start the color picker.

This method does not support real-time color value display.

```
void onSuccessCallback(void *userData, HMS_GCP_PickedColorInfo pickedColorInfo, const int32_t code) {
    OH_LOG_Print(LOG_APP, LOG_INFO, 0x0000, "penkit", "picked code is: %{public}d", code);
    OH_LOG_Print(LOG_APP, LOG_INFO, 0x0000, "penkit", "picked Red is: %{public}d", pickedColorInfo.color.red);
    OH_LOG_Print(LOG_APP, LOG_INFO, 0x0000, "penkit", "picked Green is:%{public}d ", pickedColorInfo.color.green);
    OH_LOG_Print(LOG_APP, LOG_INFO, 0x0000, "penkit", "picked Blue is: %{public}d", pickedColorInfo.color.blue);
    OH_LOG_Print(LOG_APP, LOG_INFO, 0x0000, "penkit", "picked Alpha is:%{public}d ", pickedColorInfo.color.alpha);
    delete userData;
}
void startPick() {
    int32_t posX = 200;
    int32_t posY = 200;
    void *userData = nullptr;
    HMS_GCP_StartColorPicker(posX, posY, onSuccessCallback, userData);
}
```

Call **HMS_GCP_StartColorPickerWithColorValue()** to start the color picker.

This method supports real-time color value display.

```
void onSuccessCallback(void *userData, HMS_GCP_PickedColorInfo pickedColorInfo, const int32_t code) {
    OH_LOG_Print(LOG_APP, LOG_INFO, 0x0000, "penkit", "picked code is: %{public}d", code);
    OH_LOG_Print(LOG_APP, LOG_INFO, 0x0000, "penkit", "picked Red is: %{public}d", pickedColorInfo.color.red);
    OH_LOG_Print(LOG_APP, LOG_INFO, 0x0000, "penkit", "picked Green is:%{public}d ", pickedColorInfo.color.green);
    OH_LOG_Print(LOG_APP, LOG_INFO, 0x0000, "penkit", "picked Blue is: %{public}d", pickedColorInfo.color.blue);
    OH_LOG_Print(LOG_APP, LOG_INFO, 0x0000, "penkit", "picked Alpha is:%{public}d ", pickedColorInfo.color.alpha);
    delete userData;
}
void startPickWithColorValue() {
    int32_t posX = 200;
    int32_t posY = 200;
    void *userData = nullptr;
    HMS_GCP_StartColorPickerWithColorValue(posX, posY, onSuccessCallback, userData);
}
```
