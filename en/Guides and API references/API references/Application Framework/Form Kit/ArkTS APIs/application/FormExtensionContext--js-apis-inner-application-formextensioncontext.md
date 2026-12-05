---
title: "FormExtensionContext"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext
fileName: js-apis-inner-application-formextensioncontext
lang: en
section: "Guides and API references > API references > Application Framework > Form Kit > ArkTS APIs > application"
updated: "2026-12-02 11:56:21"
---
# FormExtensionContext

The FormExtensionContext module provides APIs and capabilities of FormExtensionAbility.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### FormExtensionContext

The FormExtensionContext module is the context of [FormExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability). It inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext) and is used to obtain context information related to widgets. It is applicable to widget development scenarios.

**System capability**: SystemCapability.Ability.Form

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 11.

#### How to Use

FormExtensionContext is mainly used to query information about the associated FormExtensionAbility, module configuration information, and HAP information. You can use the corresponding information based on the service requirements.

```
import { FormExtensionAbility, formBindingData } from '@kit.FormKit';
import { Want } from '@kit.AbilityKit';

export default class MyFormExtensionAbility extends FormExtensionAbility {
  onAddForm(want: Want) {
    console.info(`FormExtensionAbility onAddForm, want: ${want.abilityName}`);
    let formData: Record<string, string> = {
      'temperature': '11c',
      'time': '11:00'
    };
    console.info("current language is:", this.context.config.language);
    return formBindingData.createFormBindingData(formData);
  }
};
```
