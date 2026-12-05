---
title: "drawing_gpu_context.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-gpu-context-h
fileName: capi-drawing-gpu-context-h
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Header Files"
updated: "2026-12-02 11:53:43"
---
# drawing_gpu_context.h

#### Overview

Declares the functions related to the GPU context object in the drawing module, which are used to create, configure, and destroy the GPU context object, providing the context environment required for GPU-accelerated rendering in the drawing module.

This module adopts a single-thread model, and the caller is responsible for managing thread safety and context state switching.

**File to include:** <native_drawing/drawing_gpu_context.h>

**Library**: libnative_drawing.so

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_Drawing_GpuContextOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-gpucontextoptions) | OH_Drawing_GpuContextOptions | Describes the options about the GPU context. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_Drawing_GpuContext* OH_Drawing_GpuContextCreateFromGL(OH_Drawing_GpuContextOptions gpuContextOptions)](#oh_drawing_gpucontextcreatefromgl) | Creates a GPU context object that uses OpenGL as the backend interface. After the created GPU context object is no longer needed, call [OH_Drawing_GpuContextDestroy()](#oh_drawing_gpucontextdestroy) to destroy it and reclaim the memory. (deprecated) |
| [OH_Drawing_GpuContext* OH_Drawing_GpuContextCreate(void)](#oh_drawing_gpucontextcreate) | Creates a GPU context object. The backend type used depends on the running device. After the created GPU context object is no longer needed, call [OH_Drawing_GpuContextDestroy()](#oh_drawing_gpucontextdestroy) to destroy it and reclaim the memory. |
| [void OH_Drawing_GpuContextDestroy(OH_Drawing_GpuContext* gpuContext)](#oh_drawing_gpucontextdestroy) | Destroys a GPU context object and reclaims the memory occupied by the object. After this API is called, the pointer to the GPU context object becomes invalid and cannot be used again or passed to this API repeatedly. |

#### Function Description

#### OH_Drawing_GpuContextCreateFromGL()

```
OH_Drawing_GpuContext* OH_Drawing_GpuContextCreateFromGL(OH_Drawing_GpuContextOptions gpuContextOptions)
```

**Description**

Creates a GPU context object that uses OpenGL as the backend interface. After the created GPU context object is no longer needed, call [OH_Drawing_GpuContextDestroy()](#oh_drawing_gpucontextdestroy) to destroy it and reclaim the memory.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Deprecated from**: 18

**Alternative API:** [OH_Drawing_GpuContextCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-gpu-context-h#oh_drawing_gpucontextcreate)

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_GpuContextOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-gpucontextoptions) gpuContextOptions | GPU context option [OH_Drawing_GpuContextOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-gpucontextoptions), used to configure the created GPU context object. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_GpuContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-gpucontext)* | Returns a pointer to the created GPU context object [OH_Drawing_GpuContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-gpucontext). |

#### OH_Drawing_GpuContextCreate()

```
OH_Drawing_GpuContext* OH_Drawing_GpuContextCreate(void)
```

**Description**

Creates a GPU context object. The backend type used depends on the running device. After the created GPU context object is no longer needed, call [OH_Drawing_GpuContextDestroy()](#oh_drawing_gpucontextdestroy) to destroy it and reclaim the memory.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 16

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_GpuContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-gpucontext)* | Returns a pointer to the created GPU context object [OH_Drawing_GpuContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-gpucontext). |

#### OH_Drawing_GpuContextDestroy()

```
void OH_Drawing_GpuContextDestroy(OH_Drawing_GpuContext* gpuContext)
```

**Description**

Destroys a GPU context object and reclaims the memory occupied by the object. After this API is called, the pointer to the GPU context object becomes invalid and cannot be used again or passed to this API repeatedly.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_GpuContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-gpucontext)* gpuContext | Pointer to the GPU context object. After the call, the pointer becomes invalid and cannot be used again. Otherwise, undefined behavior or program crash may occur. |
