---
title: "OH_ArkUI_FontConfigs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-fontconfigs
fileName: capi-arkui-nativemodule-oh-arkui-fontconfigs
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:58:04"
---
# OH_ArkUI_FontConfigs

```
typedef struct OH_ArkUI_FontConfigs OH_ArkUI_FontConfigs
```

#### Overview

Defines the font configurations of text. Currently, it supports setting and obtaining the font weight configuration through related APIs, and is applicable to scenarios that require custom font weight display effects. You can create a font configuration object through the [OH_ArkUI_FontConfigs_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h#oh_arkui_fontconfigs_create) API and destroy it through the [OH_ArkUI_FontConfigs_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h#oh_arkui_fontconfigs_destroy) API. After the configurations are created, you can set and query them through the following APIs: set the font weight configuration through the [OH_ArkUI_FontConfigs_SetFontWeightConfigs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h#oh_arkui_fontconfigs_setfontweightconfigs) API, and obtain the font weight configuration through the [OH_ArkUI_FontConfigs_GetFontWeightConfigs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h#oh_arkui_fontconfigs_getfontweightconfigs) API.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [text.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h)
