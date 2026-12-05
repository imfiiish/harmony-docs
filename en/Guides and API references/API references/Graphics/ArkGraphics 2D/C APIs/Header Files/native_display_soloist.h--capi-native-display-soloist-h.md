---
title: "native_display_soloist.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-display-soloist-h
fileName: capi-native-display-soloist-h
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Header Files"
updated: "2026-12-02 11:53:42"
---
# native_display_soloist.h

#### Overview

This file declares the functions for obtaining and using native display soloist.

**File to include**: <native_display_soloist/native_display_soloist.h>

**Library**: libnative_display_soloist.so

**System capability**: SystemCapability.Graphic.Graphic2D.HyperGraphicManager

**Since**: 12

**Related module**: [NativeDisplaySoloist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [DisplaySoloist_ExpectedRateRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist-displaysoloist-expectedraterange) | DisplaySoloist_ExpectedRateRange | Describes the expected frame rate range. |
| [OH_DisplaySoloist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist-oh-displaysoloist) | OH_DisplaySoloist | Provides the declaration of an **OH_DisplaySoloist** struct. |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void (*OH_DisplaySoloist_FrameCallback)(long long timestamp, long long targetTimestamp, void* data)](#oh_displaysoloist_framecallback) | OH_DisplaySoloist_FrameCallback | Defines the pointer to an OH_DisplaySoloist callback function. |
| [OH_DisplaySoloist* OH_DisplaySoloist_Create(bool useExclusiveThread)](#oh_displaysoloist_create) | - | Creates an **OH_DisplaySoloist** instance. A new **OH_DisplaySoloist** instance is created each time this API is called. |
| [int32_t OH_DisplaySoloist_Destroy(OH_DisplaySoloist* displaySoloist)](#oh_displaysoloist_destroy) | - | Destroys an **OH_DisplaySoloist** object and reclaims the memory occupied. |
| [int32_t OH_DisplaySoloist_Start(OH_DisplaySoloist* displaySoloist, OH_DisplaySoloist_FrameCallback callback, void* data)](#oh_displaysoloist_start) | - | Sets a callback function for each frame. The callback function is triggered each time a VSync signal arrives. |
| [int32_t OH_DisplaySoloist_Stop(OH_DisplaySoloist* displaySoloist)](#oh_displaysoloist_stop) | - | Stops requesting the next VSync signal and triggering the callback function. |
| [int32_t OH_DisplaySoloist_SetExpectedFrameRateRange(OH_DisplaySoloist* displaySoloist, DisplaySoloist_ExpectedRateRange* range)](#oh_displaysoloist_setexpectedframeraterange) | - | Sets the expected frame rate range. |

#### Function Description

#### OH_DisplaySoloist_FrameCallback()

```
typedef void (*OH_DisplaySoloist_FrameCallback)(long long timestamp, long long targetTimestamp, void* data)
```

**Description**

Defines the pointer to an OH_DisplaySoloist callback function.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| long long timestamp | Current frame VSync timestamp. |
| long long targetTimestamp | Expected VSync timestamp of the next frame. |
| void* data | Pointer to user-defined data. |

#### OH_DisplaySoloist_Create()

```
OH_DisplaySoloist* OH_DisplaySoloist_Create(bool useExclusiveThread)
```

**Description**

Creates an **OH_DisplaySoloist** instance. A new **OH_DisplaySoloist** instance is created each time this API is called.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| bool useExclusiveThread | Whether the **OH_DisplaySoloist** instance is an exclusive thread. **true** means yes; **false** otherwise. |

**Returns**

| Type | Description |
| --- | --- |
| OH_DisplaySoloist* | Returns the pointer to the [OH_DisplaySoloist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist-oh-displaysoloist) instance created if the operation is successful; returns a null pointer otherwise. The failure cause may be out of memory. |

#### OH_DisplaySoloist_Destroy()

```
int32_t OH_DisplaySoloist_Destroy(OH_DisplaySoloist* displaySoloist)
```

**Description**

Destroys an **OH_DisplaySoloist** object and reclaims the memory occupied.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_DisplaySoloist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist-oh-displaysoloist)* displaySoloist | Pointer to the [OH_DisplaySoloist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist-oh-displaysoloist) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Returns **0** if the operation is successful; returns **-1** otherwise. |

#### OH_DisplaySoloist_Start()

```
int32_t OH_DisplaySoloist_Start(OH_DisplaySoloist* displaySoloist, OH_DisplaySoloist_FrameCallback callback, void* data)
```

**Description**

Sets a callback function for each frame. The callback function is triggered each time a VSync signal arrives.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_DisplaySoloist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist-oh-displaysoloist)* displaySoloist | Pointer to the [OH_DisplaySoloist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist-oh-displaysoloist) instance. |
| [OH_DisplaySoloist_FrameCallback](#oh_displaysoloist_framecallback) callback | Callback function to be triggered when the next VSync signal arrives. |
| void* data | Pointer to the user-defined data struct. The type is void. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Returns **0** if the operation is successful; returns **-1** otherwise. |

#### OH_DisplaySoloist_Stop()

```
int32_t OH_DisplaySoloist_Stop(OH_DisplaySoloist* displaySoloist)
```

**Description**

Stops requesting the next VSync signal and triggering the callback function.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_DisplaySoloist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist-oh-displaysoloist)* displaySoloist | Pointer to the [OH_DisplaySoloist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist-oh-displaysoloist) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Returns **0** if the operation is successful; returns **-1** otherwise. |

#### OH_DisplaySoloist_SetExpectedFrameRateRange()

```
int32_t OH_DisplaySoloist_SetExpectedFrameRateRange(OH_DisplaySoloist* displaySoloist, DisplaySoloist_ExpectedRateRange* range)
```

**Description**

Sets the expected frame rate range.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_DisplaySoloist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist-oh-displaysoloist)* displaySoloist | Pointer to the [OH_DisplaySoloist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist-oh-displaysoloist) instance. |
| [DisplaySoloist_ExpectedRateRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist-displaysoloist-expectedraterange)* range | Pointer to the [DisplaySoloist_ExpectedRateRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist-displaysoloist-expectedraterange) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Returns **0** if the operation is successful; returns **-1** otherwise. |
