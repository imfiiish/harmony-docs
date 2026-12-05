---
title: "PreviewOutput_Callbacks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-previewoutput-callbacks
fileName: capi-oh-camera-previewoutput-callbacks
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:43"
---
# PreviewOutput_Callbacks

```
typedef struct PreviewOutput_Callbacks {...} PreviewOutput_Callbacks
```

#### Overview

The struct describes the callbacks related to preview output.

**Since**: 11

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [preview_output.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-preview-output-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_PreviewOutput_OnFrameStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-preview-output-h#oh_previewoutput_onframestart) onFrameStart | Callback to report preview output frame start events. |
| [OH_PreviewOutput_OnFrameEnd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-preview-output-h#oh_previewoutput_onframeend) onFrameEnd | Callback to report preview output frame end events. |
| [OH_PreviewOutput_OnError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-preview-output-h#oh_previewoutput_onerror) onError | Callback to report preview output errors. |
