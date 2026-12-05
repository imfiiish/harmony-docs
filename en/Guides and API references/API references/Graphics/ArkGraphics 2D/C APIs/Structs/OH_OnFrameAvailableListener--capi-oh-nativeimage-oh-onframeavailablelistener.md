---
title: "OH_OnFrameAvailableListener"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativeimage-oh-onframeavailablelistener
fileName: capi-oh-nativeimage-oh-onframeavailablelistener
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:47"
---
# OH_OnFrameAvailableListener

```
typedef struct OH_OnFrameAvailableListener {...} OH_OnFrameAvailableListener
```

#### Overview

Defines an **OH_NativeImage** listener, which is registered through [OH_NativeImage_SetOnFrameAvailableListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-image-h#oh_nativeimage_setonframeavailablelistener). The listener triggers a callback when a frame is available.

**Since**: 11

**Related module**: [OH_NativeImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativeimage)

**Header file**: [native_image.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-image-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| void* context | User-defined context information, which is returned when the callback is triggered. |
| [OH_OnFrameAvailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-image-h#oh_onframeavailable) onFrameAvailable | Callback function triggered when a frame is available. |

#### Member Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void (*OH_OnFrameAvailable)(void *context)](#oh_onframeavailable) | OH_OnFrameAvailable() | Callback function triggered when a frame is available. **Since**: 11 **System capability**: SystemCapability.Graphic.Graphic2D.NativeImage |

#### Member Function Description

#### OH_OnFrameAvailable()

```
typedef void (*OH_OnFrameAvailable)(void *context)
```

**Item**

Callback function triggered when a frame is available.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeImage

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| void *context | User-defined context information, which is returned when the callback is triggered. |
