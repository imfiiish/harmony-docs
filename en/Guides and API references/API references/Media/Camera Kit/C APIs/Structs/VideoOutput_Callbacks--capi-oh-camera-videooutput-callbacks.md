---
title: "VideoOutput_Callbacks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-videooutput-callbacks
fileName: capi-oh-camera-videooutput-callbacks
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:43"
---
# VideoOutput_Callbacks

```
typedef struct VideoOutput_Callbacks {...} VideoOutput_Callbacks
```

#### Overview

The struct describes the callbacks related to video output.

**Since**: 11

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [video_output.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-output-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_VideoOutput_OnFrameStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-output-h#oh_videooutput_onframestart) onFrameStart | Callback to report video output frame start events. |
| [OH_VideoOutput_OnFrameEnd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-output-h#oh_videooutput_onframeend) onFrameEnd | Callback to report video output frame end events. |
| [OH_VideoOutput_OnError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-output-h#oh_videooutput_onerror) onError | Callback to report video output errors. |
