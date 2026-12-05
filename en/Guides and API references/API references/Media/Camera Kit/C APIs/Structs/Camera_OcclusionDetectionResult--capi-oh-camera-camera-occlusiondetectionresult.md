---
title: "Camera_OcclusionDetectionResult"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-occlusiondetectionresult
fileName: capi-oh-camera-camera-occlusiondetectionresult
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:44"
---
# Camera_OcclusionDetectionResult

```
typedef struct Camera_OcclusionDetectionResult {...} Camera_OcclusionDetectionResult
```

#### Overview

Provides the check result for whether a camera lens is blocked or dirty.

**Since**: 23

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [camera.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool isCameraOccluded | Checks whether the camera lens is blocked. The value **true** indicates that the camera lens is blocked, and **false** indicates the opposite. |
| bool isCameraLensDirty | Whether the camera lens is dirty. The value **true** indicates that the camera lens is dirty, and **false** indicates the opposite. |
