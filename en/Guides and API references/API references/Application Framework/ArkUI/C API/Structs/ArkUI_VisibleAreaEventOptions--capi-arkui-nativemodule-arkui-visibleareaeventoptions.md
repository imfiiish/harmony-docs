---
title: "ArkUI_VisibleAreaEventOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-visibleareaeventoptions
fileName: capi-arkui-nativemodule-arkui-visibleareaeventoptions
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# ArkUI_VisibleAreaEventOptions

```
typedef struct ArkUI_VisibleAreaEventOptions ArkUI_VisibleAreaEventOptions
```

#### Overview

Defines the options for visible area change listening, including the threshold array, expected update interval, and visible area calculation mode. This struct is suitable for scenarios where you need to listen for visible area changes of a component and trigger updates at specified thresholds.

Before using this struct type, you need to call [OH_ArkUI_VisibleAreaEventOptions_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-attributes-h#oh_arkui_visibleareaeventoptions_create) to create an **ArkUI_VisibleAreaEventOptions** object. Then, you can configure listening behavior using the following APIs:

Use [OH_ArkUI_VisibleAreaEventOptions_SetRatios](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-attributes-h#oh_arkui_visibleareaeventoptions_setratios) to set a threshold array, which defines the threshold conditions for triggering visible area changes.

Use [OH_ArkUI_VisibleAreaEventOptions_SetExpectedUpdateInterval](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-attributes-h#oh_arkui_visibleareaeventoptions_setexpectedupdateinterval) to set an expected update interval, which defines the minimum time interval between two visible area change notifications.

Use [OH_ArkUI_VisibleAreaEventOptions_SetMeasureFromViewport](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-attributes-h#oh_arkui_visibleareaeventoptions_setmeasurefromviewport) to set a calculation mode of a visible area, which defines whether to calculate the visible ratio from the viewport area.

To obtain the parameter values that have been set, you can:

Use [OH_ArkUI_VisibleAreaEventOptions_GetRatios](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-attributes-h#oh_arkui_visibleareaeventoptions_getratios) to obtain the threshold array.

Use [OH_ArkUI_VisibleAreaEventOptions_GetExpectedUpdateInterval](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-attributes-h#oh_arkui_visibleareaeventoptions_getexpectedupdateinterval) to obtain the expected update interval.

Use [OH_ArkUI_VisibleAreaEventOptions_GetMeasureFromViewport](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-attributes-h#oh_arkui_visibleareaeventoptions_getmeasurefromviewport) to obtain the visible area calculation mode.

After using the object, call [OH_ArkUI_VisibleAreaEventOptions_Dispose](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-attributes-h#oh_arkui_visibleareaeventoptions_dispose) to dispose of the resources.

**Since**: 17

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [common_attributes.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-attributes-h)
