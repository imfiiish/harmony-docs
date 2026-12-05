---
title: "Class (GestureHandlingResolution)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-gesturehandlingresolution
fileName: arkts-apis-uicontext-gesturehandlingresolution
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > @ohos.arkui.UIContext (UIContext)"
updated: "2026-12-02 12:00:21"
---
# Class (GestureHandlingResolution)

Declares the smart gesture handling result.

**Since**: 26.0.0

#### constructor

constructor(isConsumed: boolean)

Constructor for the smart gesture handling result.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isConsumed | boolean | Yes | Whether to consume the current smart gesture. The value **true** means to consume the current smart gesture. In this case, if [selectedProposal](#properties) is not set, the system default action handling is used; if [selectedProposal](#properties) is set, custom action handling is used. The value **false** means not to consume, and the system treats this smart gesture as unhandled. |

#### Properties

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isConsumed | boolean | No | No | Whether to consume the current smart gesture. The value **true** means to consume the current smart gesture. In this case, if **selectedProposal** is not set, the system default action handling is used; if **selectedProposal** is set, custom action handling is used. The value **false** means not to consume, and the system treats this smart gesture as unhandled. |
| selectedProposal | [BaseGestureHandlingProposal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-basegesturehandlingproposal) | No | Yes | Smart gesture handling behavior specified by the user. When **isConsumed** is **true**, if **selectedProposal** is not set, the system default action handling is used; if **selectedProposal** is set, custom action handling is used. When **isConsumed** is **false**, the setting of **selectedProposal** does not take effect. |
