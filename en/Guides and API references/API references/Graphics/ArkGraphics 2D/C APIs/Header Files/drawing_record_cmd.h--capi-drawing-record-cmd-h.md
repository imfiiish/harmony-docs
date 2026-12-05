---
title: "drawing_record_cmd.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-record-cmd-h
fileName: capi-drawing-record-cmd-h
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Header Files"
updated: "2026-12-02 11:53:47"
---
# drawing_record_cmd.h

#### Overview

This file declares the functions related to a recording command object.

**File to include**: <native_drawing/drawing_record_cmd.h>

**Library**: libnative_drawing.so

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 13

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [OH_Drawing_RecordCmdUtils* OH_Drawing_RecordCmdUtilsCreate(void)](#oh_drawing_recordcmdutilscreate) | Creates an **OH_Drawing_RecordCmdUtils** object. |
| [OH_Drawing_ErrorCode OH_Drawing_RecordCmdUtilsDestroy(OH_Drawing_RecordCmdUtils* recordCmdUtils)](#oh_drawing_recordcmdutilsdestroy) | Destroys an **OH_Drawing_RecordCmdUtils** object and reclaims the memory occupied by the object. |
| [OH_Drawing_ErrorCode OH_Drawing_RecordCmdUtilsBeginRecording(OH_Drawing_RecordCmdUtils* recordCmdUtils,int32_t width, int32_t height, OH_Drawing_Canvas** canvas)](#oh_drawing_recordcmdutilsbeginrecording) | Starts recording. This API must be used together with [OH_Drawing_RecordCmdUtilsFinishRecording](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-record-cmd-h#oh_drawing_recordcmdutilsfinishrecording). The **OH_Drawing_RecordCmdUtils** object generates a canvas object of the recording type and calls the interface of the drawing object to record all drawing commands. |
| [OH_Drawing_ErrorCode OH_Drawing_RecordCmdUtilsFinishRecording(OH_Drawing_RecordCmdUtils* recordCmdUtils,OH_Drawing_RecordCmd** recordCmd)](#oh_drawing_recordcmdutilsfinishrecording) | Stops video recording. This function must be called after [OH_Drawing_RecordCmdUtilsBeginRecording](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-record-cmd-h#oh_drawing_recordcmdutilsbeginrecording). The **OH_Drawing_RecordCmdUtils** object ends recording and stores the drawing commands recorded by the canvas object of the recording type into the generated [OH_Drawing_RecordCmdUtilsBeginRecording](#oh_drawing_recordcmdutilsbeginrecording) object. |
| [OH_Drawing_ErrorCode OH_Drawing_RecordCmdDestroy(OH_Drawing_RecordCmd* recordCmd)](#oh_drawing_recordcmddestroy) | Destroys an **OH_Drawing_RecordCmd** object and reclaims the memory occupied by the object. |

#### Function Description

#### OH_Drawing_RecordCmdUtilsCreate()

```
OH_Drawing_RecordCmdUtils* OH_Drawing_RecordCmdUtilsCreate(void)
```

**Description**

Creates an **OH_Drawing_RecordCmdUtils** object.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 13

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_RecordCmdUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-recordcmdutils)* | Returns the pointer to the **OH_Drawing_RecordCmdUtils** object created. |

#### OH_Drawing_RecordCmdUtilsDestroy()

```
OH_Drawing_ErrorCode OH_Drawing_RecordCmdUtilsDestroy(OH_Drawing_RecordCmdUtils* recordCmdUtils)
```

**Description**

Destroys an **OH_Drawing_RecordCmdUtils** object and reclaims the memory occupied by the object.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_RecordCmdUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-recordcmdutils)* recordCmdUtils | Pointer to an [OH_Drawing_RecordCmdUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-recordcmdutils) object. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcode) | Returns one of the following result codes: **OH_DRAWING_SUCCESS** if the operation is successful. **OH_DRAWING_ERROR_INVALID_PARAMETER** if **recordCmdUtils** is NULL. |

#### OH_Drawing_RecordCmdUtilsBeginRecording()

```
OH_Drawing_ErrorCode OH_Drawing_RecordCmdUtilsBeginRecording(OH_Drawing_RecordCmdUtils* recordCmdUtils,int32_t width, int32_t height, OH_Drawing_Canvas** canvas)
```

**Description**

Starts recording. This API must be used together with [OH_Drawing_RecordCmdUtilsFinishRecording](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-record-cmd-h#oh_drawing_recordcmdutilsfinishrecording).

The **OH_Drawing_RecordCmdUtils** object generates a canvas object of the recording type and calls the interface of the drawing object to record all drawing commands.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_RecordCmdUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-recordcmdutils)* recordCmdUtils | Pointer to an [OH_Drawing_RecordCmdUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-recordcmdutils) object. |
| int32_t width | Width of the canvas. |
| int32_t height | Height of the canvas. |
| [OH_Drawing_Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-canvas)** canvas | Double pointer to the [OH_Drawing_Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-canvas) object. You do not need to release this pointer. This object does not support nested calling of [OH_Drawing_CanvasDrawRecordCmd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-canvas-h#oh_drawing_canvasdrawrecordcmd). |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcode) | Returns one of the following result codes: **OH_DRAWING_SUCCESS** if the operation is successful. **OH_DRAWING_ERROR_INVALID_PARAMETER** if either **recordCmdUtils** or **canvas** is NULL. **OH_DRAWING_ERROR_INVALID_PARAMETER** if either **width** or **height** is less than 0. **OH_DRAWING_ERROR_ALLOCATION_FAILED** if the system memory is insufficient. |

#### OH_Drawing_RecordCmdUtilsFinishRecording()

```
OH_Drawing_ErrorCode OH_Drawing_RecordCmdUtilsFinishRecording(OH_Drawing_RecordCmdUtils* recordCmdUtils,OH_Drawing_RecordCmd** recordCmd)
```

**Description**

Stops video recording. This function must be called after [OH_Drawing_RecordCmdUtilsBeginRecording](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-record-cmd-h#oh_drawing_recordcmdutilsbeginrecording).

The **OH_Drawing_RecordCmdUtils** object ends recording and stores the drawing commands recorded by the canvas object of the recording type into the generated [OH_Drawing_RecordCmdUtilsBeginRecording](#oh_drawing_recordcmdutilsbeginrecording) object.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_RecordCmdUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-recordcmdutils)* recordCmdUtils | Pointer to an [OH_Drawing_RecordCmdUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-recordcmdutils) object. |
| [OH_Drawing_RecordCmd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-recordcmd)** recordCmd | Double pointer to the [OH_Drawing_RecordCmd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-recordcmd) object. You need to call [OH_Drawing_CanvasDrawRecordCmd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-canvas-h#oh_drawing_canvasdrawrecordcmd) to draw the object, and call [OH_Drawing_RecordCmdDestroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-record-cmd-h#oh_drawing_recordcmddestroy) to release it. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcode) | Returns one of the following result codes: **OH_DRAWING_SUCCESS** if the operation is successful. **OH_DRAWING_ERROR_INVALID_PARAMETER** if either **recordCmdUtils** or **recordCmd** is NULL. **OH_DRAWING_ERROR_ALLOCATION_FAILED** if the system memory is insufficient. |

#### OH_Drawing_RecordCmdDestroy()

```
OH_Drawing_ErrorCode OH_Drawing_RecordCmdDestroy(OH_Drawing_RecordCmd* recordCmd)
```

**Description**

Destroys an **OH_Drawing_RecordCmd** object and reclaims the memory occupied by the object.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_RecordCmd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-recordcmd)* recordCmd | Pointer to an [OH_Drawing_RecordCmd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-recordcmd) object. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcode) | Returns one of the following result codes: **OH_DRAWING_SUCCESS** if the operation is successful. **OH_DRAWING_ERROR_INVALID_PARAMETER** if **recordCmd** is NULL. |
