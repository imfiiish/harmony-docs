---
title: "PhotoOutput_Callbacks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-photooutput-callbacks
fileName: capi-oh-camera-photooutput-callbacks
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:43"
---
# PhotoOutput_Callbacks

```
typedef struct PhotoOutput_Callbacks {...} PhotoOutput_Callbacks
```

#### Overview

The struct describes the callbacks related to photo output.

**Since**: 11

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [photo_output.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_PhotoOutput_OnFrameStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_onframestart) onFrameStart | Callback to report photo output frame start events. |
| [OH_PhotoOutput_OnFrameShutter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_onframeshutter) onFrameShutter | Callback to report frame shutter events. |
| [OH_PhotoOutput_OnFrameEnd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_onframeend) onFrameEnd | Callback to report photo output frame end events. |
| [OH_PhotoOutput_OnError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_onerror) onError | Callback to report photo output errors. |
