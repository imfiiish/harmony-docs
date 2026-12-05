---
title: "Camera_ConcurrentInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-concurrentinfo
fileName: capi-oh-camera-camera-concurrentinfo
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:40"
---
# Camera_ConcurrentInfo

```
typedef struct Camera_ConcurrentInfo {...} Camera_ConcurrentInfo
```

#### Overview

The struct describes the camera's concurrency information.

**Since**: 18

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [camera.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Camera_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-device) camera | Camera instance. |
| [Camera_ConcurrentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_concurrenttype) type | Concurrency type of the camera. |
| [Camera_SceneMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_scenemode)* sceneModes | Scene modes supported by the camera. |
| [Camera_OutputCapability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-outputcapability)* outputCapabilities | Output capabilities of the camera. |
| uint32_t modeAndCapabilitySize | Output capability size of the camera. |
