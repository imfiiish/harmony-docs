---
title: "FormEditExtensionContext"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formeditextensioncontext
fileName: js-apis-inner-application-formeditextensioncontext
lang: en
section: "Guides and API references > API references > Application Framework > Form Kit > ArkTS APIs > application"
updated: "2026-12-02 11:56:39"
---
# FormEditExtensionContext

**FormEditExtensionContext**, which inherits from [UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext), is the context of [FormEditExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formeditextensionability). It is used to manage the contextual environment for widget editing scenarios, supporting the launching of the widget provider's page and the associated application's UIAbility, and is suitable for scenarios where interaction with the widget provider is required during the widget editing process.

The initial APIs of this module are supported since API version 18. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { FormEditExtensionAbility } from '@kit.FormKit';
```

#### FormEditExtensionContext

**FormEditExtensionContext** provides the capability of accessing specific **FormEditExtensionAbility** resources.

#### startSecondPage

startSecondPage(want: Want): Promise<AbilityResult>

Starts the widget provider page to be edited. This API uses a promise to return the result.

**Use cases**

- When a user taps the edit button on the widget editing screen, the editing page of the widget provider needs to be opened.
- When a user needs to modify the widget configuration or content, the widget provider app is started for editing.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | Information about the editing page to be started. It must contain the **bundleName** field, and **parameters** must contain **secPageAbilityName**. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[AbilityResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-abilityresult)> | Promise used to return the result code and data when the started page exits. |

**Error codes**

For details about the error codes, see [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 202 | The application is not a system application. |
| 16500050 | An IPC connection error happened. |
| 16501000 | An internal functional error occurred. |
| 16500100 | Failed to obtain the configuration information. |

**Example**

```
import { FormEditExtensionAbility } from '@kit.FormKit';
import { UIExtensionContentSession, Want } from '@kit.AbilityKit';

const TAG: string = '[testTag] ExampleFormEditExtensionAbility'

export default class ExampleFormEditAbility extends FormEditExtensionAbility {
  abilityName: string = 'FormEditSecPageAbility'

  onSessionCreate(want: Want, session: UIExtensionContentSession) {
    try {
      this.context.startSecondPage({
        bundleName: 'com.example.formEditDemo',
        parameters: {
          "secPageAbilityName": this.abilityName
        }

      }).then(data => {
        console.info(TAG, `startSecondPage result want: ${data.resultCode}`)
      });
    } catch (e) {
      console.error(TAG, `startSecondPage failed, code: ${e.code}, message: ${e.message}`)
      return
    }
  }
}
```

#### startUIAbility23+

startUIAbility(want: Want): Promise<void>

Starts UIAbility of the application to which a widget belongs. This API uses a promise to return the result. Note: This API must be called when the widget editing page is in the foreground. If the page is not in the foreground, error code 16501014 will be returned.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want#want) | Yes | Want information of the UIAbility to be started. It must contain the **abilityName** field. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Widget Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form) and [Ability Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-ability).

| ID | Error Message |
| --- | --- |
| 16500050 | An IPC connection error happened. |
| 16500100 | Failed to obtain the configuration information. |
| 16000130 | The target UIAbility does not belong to the caller. |
| 16501014 | The form edit page is not in the foreground. The current operation is not supported. |
| 16000121 | The target component type is not a UIAbility. |

**Example**

```
import { FormEditExtensionAbility } from '@kit.FormKit'
import { Want, UIExtensionContentSession } from '@kit.AbilityKit';

const TAG: string = '[testTag] ExampleFormEditExtensionAbility'

export default class ExampleFormEditAbility extends FormEditExtensionAbility {
  abilityName: string = 'FormEditSecPageAbility'

  onSessionCreate(want: Want, session: UIExtensionContentSession) {
    try {
      this.context.startUIAbility({
        abilityName: 'EntryAbility1',
      }).then(() => {
        console.info(TAG, `startUIAbility success`);
      });
    } catch (e) {
      console.error(TAG, `startUIAbility failed, code: ${e.code}, message: ${e.message}`);
      return
    }
  }
}
```
