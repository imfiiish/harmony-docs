---
title: "OH_ArkUI_ImageAttachment"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment
fileName: capi-arkui-nativemodule-oh-arkui-imageattachment
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_ArkUI_ImageAttachment

```
typedef struct OH_ArkUI_ImageAttachment OH_ArkUI_ImageAttachment
```

#### Overview

Defines an image object used to embed image content in a styled string. As a component of the styled string, the image can be attached to the styled string to implement mixed text and image layout after the image source and style attributes are set.

Call [OH_ArkUI_ImageAttachment_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_imageattachment_create) to create an image style object.

Call [OH_ArkUI_ImageAttachment_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_imageattachment_destroy) to destroy the image style object.

After the object is created, call the **OH_ArkUI_ImageAttachment_SetXXX** series APIs to set style attributes, for example, call [OH_ArkUI_ImageAttachment_SetPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_imageattachment_setpixelmap) to set the image source.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [styled_string.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h)
