---
title: "ArkUI_DialogDismissEvent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-dialogdismissevent
fileName: capi-arkui-nativemodule-arkui-dialogdismissevent
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:58:55"
---
# ArkUI_DialogDismissEvent

```
typedef struct ArkUI_DialogDismissEvent ArkUI_DialogDismissEvent
```

#### Overview

Defines a dialog box dismissal event object, which is used to notify you when a dialog box is dismissed and is suitable for scenarios where the dialog box dismissal event needs to be listened for. This event object uses a callback mechanism. When a dialog box triggers a dismissal operation, the system creates and passes this event object to the callback function you register. Through this object, you can obtain the dismissal reason, set whether to intercept the dismissal, or pass custom data. This event object does not expose its internal members. You need to use the corresponding APIs (such as [OH_ArkUI_DialogDismissEvent_SetShouldBlockDismiss](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_dialogdismissevent_setshouldblockdismiss), [OH_ArkUI_DialogDismissEvent_GetUserData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_dialogdismissevent_getuserdata), and [OH_ArkUI_DialogDismissEvent_GetDismissReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_dialogdismissevent_getdismissreason)) to obtain or set the related information.

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_dialog.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h)
