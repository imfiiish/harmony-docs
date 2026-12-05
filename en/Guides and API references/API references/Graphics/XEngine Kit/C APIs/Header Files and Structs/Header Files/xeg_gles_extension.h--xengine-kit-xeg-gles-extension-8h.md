---
title: "xeg_gles_extension.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-gles-extension-8h
fileName: xengine-kit-xeg-gles-extension-8h
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# xeg_gles_extension.h

#### Overview

OpenGL ES APIs for querying XEngine extensions.

**File to include:** <xengine/xeg_gles_extension.h>

**Library:** libxengine.so

**System capability:** SystemCapability.Graphic.XEngine

**Since:** 5.0.0(12)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

#### Summary

#### Macros

| Name | Description |
| --- | --- |
| [XEG_EXTENSIONS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_extensions) 0x01U | Serves as an input parameter of the [HMS_XEG_GetString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_getstring) API to obtain the OpenGL ES extensions supported by XEngine. |

#### Types

| Name | Description |
| --- | --- |
| typedef const GLubyte *(GL_APIENTRYP [PFN_HMS_XEG_GETSTRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_getstring)) (GLenum name) | Defines the function pointer for querying the XEngine OpenGL ES extensions. |

#### Functions

| Name | Description |
| --- | --- |
| const GLubyte * [HMS_XEG_GetString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_getstring) (GLenum name) | Queries XEngine OpenGL ES extensions. |
