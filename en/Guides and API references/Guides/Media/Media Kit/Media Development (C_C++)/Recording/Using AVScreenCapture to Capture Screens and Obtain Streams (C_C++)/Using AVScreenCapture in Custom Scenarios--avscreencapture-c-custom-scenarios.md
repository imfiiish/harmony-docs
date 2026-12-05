---
title: "Using AVScreenCapture in Custom Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avscreencapture-c-custom-scenarios
fileName: avscreencapture-c-custom-scenarios
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (C/C++) > Recording > Using AVScreenCapture to Capture Screens and Obtain Streams (C/C++)"
updated: "2026-12-02 11:48:08"
---
# Using AVScreenCapture in Custom Scenarios

AVScreenCapture enables applications to implement scenario-based custom configurations. Refer to the guidelines below for specific setup instructions.

#### Setting Screen Capture Strategies

#### Cellular Call Handling

Starting from API version 20, cellular call handling is supported.

Call [OH_AVScreenCapture_StrategyForKeepCaptureDuringCall](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_strategyforkeepcaptureduringcall) to set whether screen capture continues during cellular calls.

```
OH_AVScreenCapture_CaptureStrategy* strategy = OH_AVScreenCapture_CreateCaptureStrategy();
OH_AVScreenCapture_StrategyForKeepCaptureDuringCall(strategy, true);
OH_AVScreenCapture_SetCaptureStrategy(capture, strategy);
OH_AVScreenCapture_ReleaseCaptureStrategy(strategy);
```

#### B-Frame Encoding Control

Starting from API version 20, you can set whether to use B-frame encoding.

Call [OH_AVScreenCapture_StrategyForBFramesEncoding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_strategyforbframesencoding) to enable B-frame encoding, which helps reduce the size of captured files.

```
OH_AVScreenCapture_CaptureStrategy* strategy = OH_AVScreenCapture_CreateCaptureStrategy();
OH_AVScreenCapture_StrategyForBFramesEncoding(strategy, true);
OH_AVScreenCapture_SetCaptureStrategy(capture, strategy);
OH_AVScreenCapture_ReleaseCaptureStrategy(strategy);
```

#### Screen Capture Picker Control

Starting from API version 20, screen capture pickers can be configured on PC and 2-in-1 devices.

Starting from API version 23, screen capture pickers can be configured on phones and tablets.

Call [OH_AVScreenCapture_StrategyForPickerPopUp](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_strategyforpickerpopup) to set whether to display the screen capture picker.

```
// Create a CaptureStrategy object.
OH_AVScreenCapture_CaptureStrategy* strategy = OH_AVScreenCapture_CreateCaptureStrategy();

// Set whether to display the screen capture Picker.
// Set to true, indicating that the Picker is displayed uniformly after screen recording starts.
OH_AVScreenCapture_StrategyForPickerPopUp(strategy, true);

// Set the CaptureStrategy to the AVScreenCapture instance.
OH_AVScreenCapture_SetCaptureStrategy(capture, strategy);

// Release the CaptureStrategy object.
OH_AVScreenCapture_ReleaseCaptureStrategy(strategy);
```

Starting from API version 26.0.1, when the capture mode is [OH_CaptureMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_capturemode).OH_CAPTURE_VIRTUAL_EXTENDED_SCREEN, the Picker is not displayed, regardless of the value set by OH_AVScreenCapture_StrategyForPickerPopUp.

#### Setting Rotation Adaptation

Starting from API version 20, you can set rotation adaptation.

Call [OH_AVScreenCapture_StrategyForCanvasFollowRotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_strategyforcanvasfollowrotation) to set whether screen capture automatically follows screen rotation.

After this API is called, you do not need to call [OH_AVScreenCapture_ResizeCanvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_resizecanvas) to manually change the resolution.

```
OH_AVScreenCapture_CaptureStrategy* strategy = OH_AVScreenCapture_CreateCaptureStrategy();
// Set StrategyForCanvasFollowRotation to true to enable automatic rotation following. This will automatically adjust the virtual screen size after a rotation, ensuring the output follows the rotation promptly.
OH_AVScreenCapture_StrategyForCanvasFollowRotation(strategy, true);
OH_AVScreenCapture_SetCaptureStrategy(capture, strategy);
OH_AVScreenCapture_ReleaseCaptureStrategy(strategy);
```

#### Setting Microphone Control

Call [OH_AVScreenCapture_SetMicrophoneEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_setmicrophoneenabled) to enable or disable the microphone during screen capture. The microphone is enabled by default.

To use the microphone during screen capture, you must:

- Configure the ohos.permission.MICROPHONE permission. For details, see Requesting User Authorization.
- Apply for a continuous task. For details, see Continuous Task.

```
bool isMic = true;
OH_AVScreenCapture_SetMicrophoneEnabled(g_avCapture, isMic);
```

#### Setting Privacy Mode

Starting from API version 20, you can use [OH_AVScreenCapture_StrategyForPrivacyMaskMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_strategyforprivacymaskmode) to set the privacy window mask mode for screen recording.

```
// Set value to 0 to indicate full-screen masking mode. Set value to 1 to indicate window masking mode. The default is full-screen masking mode. You can select an appropriate value based on actual requirements.
int value = PRIVACY_MASK_MODE_FULL_SCREEN;
OH_AVScreenCapture_CaptureStrategy* strategy = OH_AVScreenCapture_CreateCaptureStrategy();
OH_AVScreenCapture_StrategyForPrivacyMaskMode(strategy, value);
OH_AVScreenCapture_SetCaptureStrategy(capture, strategy);
OH_AVScreenCapture_ReleaseCaptureStrategy(strategy);
```

Starting from API version 12, you can call [OH_AVScreenCapture_SkipPrivacyMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_skipprivacymode) to set windows exempt from privacy masking during screen capture. Currently, you must pass all privacy child window and main window IDs. Pass an empty array to cancel privacy mode exemptions.

```
std::vector<int> windowIdsSkipPrivacy = {};
OH_AVScreenCapture_SkipPrivacyMode(capture, windowIdsSkipPrivacy.empty() ? nullptr : &windowIdsSkipPrivacy[0],
    static_cast<int32_t>(windowIdsSkipPrivacy.size()));
```

#### Setting the Capture Area

Starting from API version 20, you can configure the capture area.

You can set the area coordinates and size as needed. Call [OH_AVScreenCapture_SetCaptureArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_setcapturearea) to set the area to capture. The following example creates a rectangular area 100 px wide and 100 px high, starting from (0, 0). This API can be called both before and after screen recording starts.

```
OH_Rect* region = new OH_Rect;
region->x = 0;
region->y = 0;
region->width = CAPTURE_REGION_SIZE;
region->height = CAPTURE_REGION_SIZE;
uint64_t regionDisplayId = 0; // Pass in the screen ID where the rectangular region is located.
OH_AVScreenCapture_SetCaptureArea(capture, regionDisplayId, region);
delete region;
region = nullptr;
```

#### Setting Cursor Visibility

Starting from API version 15, you can set cursor visibility during capture.

Call [OH_AVScreenCapture_ShowCursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_showcursor) to set cursor visibility during capture. This API can be called both before and after capture starts.

```
OH_AVScreenCapture_ShowCursor(g_avCapture, false);
```

#### Setting the Maximum Frame Rate

Starting from API version 14, you can set the maximum frame rate.

Call [OH_AVScreenCapture_SetMaxVideoFrameRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_setmaxvideoframerate) to set the maximum frame rate for screen capture. This API must be called after capture starts.

```
OH_AVScreenCapture_SetMaxVideoFrameRate(g_avCapture, CAPTURE_VIDEO_FRAME_RATE);
```

#### Setting Screen Resolution

Use [OH_AVScreenCapture_ResizeCanvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_resizecanvas) to adjust the screen capture resolution. This API must be called after screen capture starts. The resolution is subject to range limits. The maximum video width and height must not exceed the ranges defined by [OH_AVCapability_GetVideoWidthRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcapability-h#oh_avcapability_getvideowidthrange) and [OH_AVCapability_GetVideoHeightRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcapability-h#oh_avcapability_getvideoheightrange).

```
OH_AVScreenCapture_ResizeCanvas(g_avCapture, CANVAS_RESIZE_WIDTH, CANVAS_RESIZE_HEIGHT);
```

#### Setting Content Filtering

Filter specific audio and windows during screen capture.

Call [OH_AVScreenCapture_ContentFilter_AddAudioContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_contentfilter_addaudiocontent) to exclude specific audio types, including system sounds and the application's own audio.

Call [OH_AVScreenCapture_ContentFilter_AddWindowContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_contentfilter_addwindowcontent) to exclude specific windows by their window IDs.

```
OH_AVScreenCapture_ContentFilter *contentFilter = OH_AVScreenCapture_CreateContentFilter();
// Filter notification sounds.
OH_AVScreenCapture_ContentFilter_AddAudioContent(contentFilter, OH_SCREEN_CAPTURE_NOTIFICATION_AUDIO);
// If a specific window needs to be excluded, fill the window ID array first.
std::vector<int> windowIdsExclude = {};
OH_AVScreenCapture_ContentFilter_AddWindowContent(contentFilter, windowIdsExclude.empty() ?
    nullptr : &windowIdsExclude[0], static_cast<int32_t>(windowIdsExclude.size()));

OH_AVScreenCapture_ExcludeContent(capture, contentFilter);
OH_AVScreenCapture_ReleaseContentFilter(contentFilter);
contentFilter = nullptr;
```

#### Additional Resources

- API reference: For details, see [native_avscreen_capture.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h).
- Sample project: This sample demonstrates screen capture using the AVScreenCapture component APIs. For details, see [Screen Capture](https://gitcode.com/openharmony/applications_app_samples/tree/master/code/DocsSample/Media/ScreenCapture/ScreenCaptureSample).
