---
title: "CaptureSession_Callbacks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-capturesession-callbacks
fileName: capi-oh-camera-capturesession-callbacks
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:41"
---
# CaptureSession_Callbacks

```
typedef struct CaptureSession_Callbacks {...} CaptureSession_Callbacks
```

#### Overview

The struct describes the callbacks related to a capture session.

**Since**: 11

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [capture_session.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-capture-session-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_CaptureSession_OnFocusStateChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-capture-session-h#oh_capturesession_onfocusstatechange) onFocusStateChange | Callback to report a focus status change of a capture session. |
| [OH_CaptureSession_OnError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-capture-session-h#oh_capturesession_onerror) onError | Callback to report a capture session error. |
