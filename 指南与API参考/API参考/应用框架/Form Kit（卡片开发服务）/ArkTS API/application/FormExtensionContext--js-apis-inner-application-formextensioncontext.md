---
title: "FormExtensionContext"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext
fileName: js-apis-inner-application-formextensioncontext
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Form Kit（卡片开发服务） > ArkTS API > application"
updated: "2026-11-30 07:18:51"
---
# FormExtensionContext

FormExtensionContext模块提供FormExtensionAbility具有的接口和能力。

本模块首批接口从API version 9开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

本模块接口仅可在Stage模型下使用。

#### FormExtensionContext

FormExtensionContext模块是[FormExtensionAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-form-formextensionability)的上下文环境，继承自[ExtensionContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-extensioncontext)，用于获取卡片相关的上下文信息，适用于卡片开发场景。

**系统能力：** SystemCapability.Ability.Form

**模型约束：** 本模块接口仅可在Stage模型下使用。

**元服务API：** 从API version 11开始，该接口支持在元服务中使用。

#### 使用说明

FormExtensionContext主要用于查询所属FormExtensionAbility的信息、Module的配置信息以及HAP包的信息，开发者可根据自身业务需求使用对应的信息。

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
