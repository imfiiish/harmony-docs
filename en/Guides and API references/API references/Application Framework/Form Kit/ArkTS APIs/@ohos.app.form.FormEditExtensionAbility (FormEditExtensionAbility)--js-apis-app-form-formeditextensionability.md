---
title: "@ohos.app.form.FormEditExtensionAbility (FormEditExtensionAbility)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formeditextensionability
fileName: js-apis-app-form-formeditextensionability
lang: en
section: "Guides and API references > API references > Application Framework > Form Kit > ArkTS APIs"
updated: "2026-12-02 11:55:40"
---
# @ohos.app.form.FormEditExtensionAbility (FormEditExtensionAbility)

The FormEditExtensionAbility module provides widget editing capability, allowing users to edit widget content within the widget provider application. It is suitable for scenarios where widget display information needs to be dynamically updated or personalized configuration is required. This module inherits from [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability).

The initial APIs of this module are supported since API version 18. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { FormEditExtensionAbility } from '@kit.FormKit';
```

#### FormEditExtensionAbility

Provides widget editing capability. After this class is inherited and lifecycle methods are implemented, a widget editing UI can be implemented, which is used to trigger widget editing in scenarios such as when the user long presses a widget.

#### Properties

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Ability.Form

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | [FormEditExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formeditextensioncontext) | No | No | Context of FormEditExtensionAbility. [FormEditExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formeditextensioncontext) inherits from [UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext#uiextensioncontext-1). It provides the capability to launch the editing page. |
