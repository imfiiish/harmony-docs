---
title: "Integrating Point Prediction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pen-point-prediction-c
fileName: pen-point-prediction-c
lang: en
section: "Guides and API references > Guides > System > Hardware > Pen Kit > Handwriting Feature Development (C/C++)"
updated: "2026-12-02 11:53:08"
---
# Integrating Point Prediction

Starting from version 6.0.0(20), the point prediction feature supports C APIs.

Integrating point prediction can reduce the latency during drawing and writing in your app and improve stylus writing experience.

#### Use Case

Obtain a touch event on the custom screen of the app, and call the point prediction API to obtain the position of the next prediction point.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/nhMC-B0-T56EooJMpnxy9g/en-us_image_0000002828669743.png?HW-CC-KV=V1&HW-CC-Date=20261205T130442Z&HW-CC-Expire=31536000000&HW-CC-Sign=053290BED8ECAC01D125378597F767C7F9E1706D7E449C785CFFCACE0C67949F)

#### API Description

| API | Description |
| --- | --- |
| int32_t [HMS_HandWrite_GetPredictPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-c#hms_handwrite_getpredictpoint)(const [HandWrite_HistoricalPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-struct-historicalpoint) *event, int32_t size, float *predictPointX, float *predictPointY) | Obtains a prediction point. |

#### Integration Procedure

Historical points need to be obtained by registering touch event callbacks on the custom rendering component (XComponent). For details about how to obtain historical touch points, please refer to [Custom Rendering (XComponent)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/napi-xcomponent-guidelines).

#### Linking the Dynamic Library in the CMake Script

```
target_include_directories(entry PUBLIC ${HMOS_SDK_NATIVE}/sysroot/usr/include) # Add this command if the header file of point prediction is missing during compilation.
target_link_directories(entry PUBLIC ${HMOS_SDK_NATIVE}/sysroot/usr/lib/aarch64-linux-ohos) # Add this command if a point prediction API link exception occurs during compilation.
target_link_libraries(entry PUBLIC libace_napi.z.so libhilog_ndk.z.so libhandwrite_ndk.z.so)
```

#### Modules to Import

```
#include <ace/xcomponent/native_interface_xcomponent.h>
#include <handwrite/native_handwrite_api.h>
#include <hilog/log.h>
```

#### Sample Code

[native_handwrite_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-headerfile-declare) provides the **HMS_HandWrite_GetPredictPoint()** API to obtain prediction points.

```
#include <ace/xcomponent/native_interface_xcomponent.h>
#include <handwrite/native_handwrite_api.h>
#include <hilog/log.h>

void DispatchTouchEvent(OH_NativeXComponent *xcomponent, void *window)
{
    int32_t historicalPointSize = 0;
    OH_NativeXComponent_HistoricalPoint *historicalPoints = nullptr;
    if (OH_NativeXComponent_GetHistoricalPoints(xcomponent, window, &historicalPointSize, &historicalPoints) !=
        OH_NATIVEXCOMPONENT_RESULT_SUCCESS) {
        OH_LOG_Print(LOG_APP, LOG_ERROR, 0x0000, "PenKit", "failed to get historical points");
        return;
    }

    std::vector<HandWrite_HistoricalPoint> handWriteHisPoints(historicalPointSize);
    for (int32_t i = 0; i < historicalPointSize; ++i) {
        handWriteHisPoints[i].x = historicalPoints[i].x;
        handWriteHisPoints[i].y = historicalPoints[i].y;
        handWriteHisPoints[i].timeStamp = historicalPoints[i].timeStamp;
        handWriteHisPoints[i].force = historicalPoints[i].force;
    }

    float predictPointX = 0.0f;
    float predictPointY = 0.0f;
    int32_t errcode = HMS_HandWrite_GetPredictPoint(handWriteHisPoints.data(), historicalPointSize, &predictPointX, &predictPointY);

    OH_LOG_Print(LOG_APP, LOG_INFO, 0x0000, "PenKit", "error code is %{public}d", errcode);
    OH_LOG_Print(LOG_APP, LOG_INFO, 0x0000, "PenKit", "predict point is (%{public}f, %{public}f)", predictPointX, predictPointY);
}
```
