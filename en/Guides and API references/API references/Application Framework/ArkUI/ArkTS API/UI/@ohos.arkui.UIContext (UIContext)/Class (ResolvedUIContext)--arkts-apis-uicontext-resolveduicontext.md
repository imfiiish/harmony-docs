---
title: "Class (ResolvedUIContext)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-resolveduicontext
fileName: arkts-apis-uicontext-resolveduicontext
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > @ohos.arkui.UIContext (UIContext)"
updated: "2026-12-02 12:00:25"
---
# Class (ResolvedUIContext)

**ResolvedUIContext** represents the UIContext instance obtained through [resolveUIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#resolveuicontext22) and its resolution policy. It is applicable to scenarios where the UIContext source policy needs to be obtained and identified.

- The initial APIs of this module are supported since API version 22. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The sample effect is subject to the actual running on a real device. The current DevEco Studio previewer does not support it.
- **ResolvedUIContext** inherits from [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) and adds the **strategy** attribute to record the resolution policy of the UIContext instance.
- The APIs of this module can be used only in the stage model.

#### Attribute

**Atomic service API**: This API can be used in atomic services since API version 22.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| strategy | [ResolveStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-e#resolvestrategy22) | No | No | Resolution policy of the [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext), used to identify the resolution rule adopted when [resolveUIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#resolveuicontext22) returns this UIContext instance. |
