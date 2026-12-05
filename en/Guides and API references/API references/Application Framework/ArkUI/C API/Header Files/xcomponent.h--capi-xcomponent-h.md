---
title: "xcomponent.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-xcomponent-h
fileName: capi-xcomponent-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Header Files"
updated: "2026-12-02 11:59:11"
---
# xcomponent.h

#### Overview

Defines the enumerations of the **XComponent** component, which are used to describe the rendering types of **XComponent**. They support EGL/OpenGL ES drawing and media data write scenarios, meeting your rendering requirements to display custom content individually or composited with the component.

**File to include:** <arkui/node_attributes/xcomponent.h>

**Library:** libace_ndk.z.so

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Since:** 12

**Related module:** [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Sample:** [xcomponent_sample](https://gitcode.com/openharmony/applications_app_samples/tree/master/code/BasicFeature/Native/XComponent3D)

#### Summary

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ArkUI_XComponentType](#arkui_xcomponenttype) | ArkUI_XComponentType | Enumerates the types of the **XComponent** component. |

#### Enumeration Description

#### ArkUI_XComponentType

```
enum ArkUI_XComponentType
```

**Description**

Enumerates the types of the **XComponent** component.

**Since:** 12

| Value | Description |
| --- | --- |
| ARKUI_XCOMPONENT_TYPE_SURFACE = 0 | The custom content of EGL/OpenGL ES and media data is displayed individually on the screen. |
| ARKUI_XCOMPONENT_TYPE_TEXTURE = 2 | The custom content of EGL/OpenGL ES and media data is composited with the **XComponent** content and then displayed on the screen. |
