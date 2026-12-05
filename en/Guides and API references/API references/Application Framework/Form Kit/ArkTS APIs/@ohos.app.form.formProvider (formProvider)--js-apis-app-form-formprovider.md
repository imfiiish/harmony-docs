---
title: "@ohos.app.form.formProvider (formProvider)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formprovider
fileName: js-apis-app-form-formprovider
lang: en
section: "Guides and API references > API references > Application Framework > Form Kit > ArkTS APIs"
updated: "2026-12-02 11:55:38"
---
# @ohos.app.form.formProvider (formProvider)

This module provides capabilities such as retrieving widget information, updating widgets, and setting widget refresh intervals. This module acts as a bridge between the widget provider and the widget management service, communicating with **FormExtension** through the IPC mechanism to perform operations like widget updates and information retrieval. It is suitable for scenarios where the widget provider needs to proactively update widget content, manage the widget lifecycle, and obtain widget running status, helping you implement dynamic widget updates and state management.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { formProvider } from '@kit.FormKit';
```

#### formProvider.setFormNextRefreshTime

setFormNextRefreshTime(formId: string, minute: number, callback: AsyncCallback<void>): void

Sets the next refresh time for a widget. This API uses an asynchronous callback to return the result. This API is applicable to scenarios where precise control over widget refresh timing is required, such as in scheduled tasks.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| formId | string | Yes | Widget ID. |
| minute | number | Yes | Interval after which the widget is refreshed, in minutes. The value range is greater than or equal to 5. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **error** is **undefined**. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1.Mandatory parameters are left unspecified; 2.Incorrect parameter types; 3.Parameter verification failed. |
| 16500050 | IPC connection error. |
| 16500060 | Service connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |
| 16501001 | The ID of the form to be operated does not exist. |
| 16501002 | The number of forms exceeds the maximum allowed. |
| 16501003 | The form cannot be operated by the current application. |

**Example**

```
import { formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';

let formId: string = '12400633174999288'; // formId of the widget. Use the actual form ID.
try {
  formProvider.setFormNextRefreshTime(formId, 5, (error: BusinessError) => {
    if (error) {
      console.error(`callback error, code: ${error.code}, message: ${error.message}`);
      return;
    }
    console.info(`formProvider setFormNextRefreshTime success`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.setFormNextRefreshTime

setFormNextRefreshTime(formId: string, minute: number): Promise<void>

Sets the next refresh time for a widget. This API uses a promise to return the result. This API is applicable to scenarios where precise control over widget refresh timing is required, such as in scheduled tasks.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| formId | string | Yes | Widget ID. |
| minute | number | Yes | Interval after which the widget is refreshed, in minutes. The value range is greater than or equal to 5. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1.Mandatory parameters are left unspecified; 2.Incorrect parameter types; 3.Parameter verification failed. |
| 16500050 | IPC connection error. |
| 16500060 | Service connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |
| 16501001 | The ID of the form to be operated does not exist. |
| 16501002 | The number of forms exceeds the maximum allowed. |
| 16501003 | The form cannot be operated by the current application. |

**Example**

```
import { formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';

let formId: string = '12400633174999288'; // formId of the widget. Use the actual form ID.
try {
  formProvider.setFormNextRefreshTime(formId, 5).then(() => {
    console.info(`formProvider setFormNextRefreshTime success`);
  }).catch((error: BusinessError) => {
    console.error(`promise error, code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.updateForm

updateForm(formId: string, formBindingData: formBindingData.FormBindingData, callback: AsyncCallback<void>): void

Updates the specified card. This API uses an asynchronous callback to return the result. This is applicable to scenarios where the card content is proactively updated when card data changes, such as weather data changes, stock price updates, and task progress updates.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| formId | string | Yes | ID of the widget to update. |
| formBindingData | [formBindingData.FormBindingData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formbindingdata#formbindingdata) | Yes | Data used for the update. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **error** is **undefined**. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1.Mandatory parameters are left unspecified; 2.Incorrect parameter types; 3.Parameter verification failed. |
| 16500050 | IPC connection error. |
| 16500060 | Service connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |
| 16501001 | The ID of the form to be operated does not exist. |
| 16501003 | The form cannot be operated by the current application. |

**Example**

```
import { formBindingData, formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';

let formId: string = '12400633174999288'; // formId of the widget. Use the actual form ID.
try {
  let param: Record<string, string> = {
    'temperature': '22c',
    'time': '22:00'
  }
  let obj: formBindingData.FormBindingData = formBindingData.createFormBindingData(param);
  formProvider.updateForm(formId, obj, (error: BusinessError) => {
    if (error) {
      console.error(`callback error, code: ${error.code}, message: ${error.message}`);
      return;
    }
    console.info(`formProvider updateForm success`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.updateForm

updateForm(formId: string, formBindingData: formBindingData.FormBindingData): Promise<void>

Updates the specified card. This API uses a promise to return the result. This is applicable to scenarios where the card content is proactively updated when card data changes, such as weather data changes, stock price updates, and task progress updates.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| formId | string | Yes | ID of the widget to update. |
| formBindingData | [formBindingData.FormBindingData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formbindingdata#formbindingdata) | Yes | Data used for the update. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1.Mandatory parameters are left unspecified; 2.Incorrect parameter types; 3.Parameter verification failed. |
| 16500050 | IPC connection error. |
| 16500060 | Service connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |
| 16501001 | The ID of the form to be operated does not exist. |
| 16501003 | The form cannot be operated by the current application. |

**Example**

```
import { formBindingData, formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';

let formId: string = '12400633174999288'; // formId of the widget. Use the actual form ID.
let param: Record<string, string> = {
  'temperature': '22c',
  'time': '22:00'
}
let obj: formBindingData.FormBindingData = formBindingData.createFormBindingData(param);
try {
  formProvider.updateForm(formId, obj).then(() => {
    console.info(`formProvider updateForm success`);
  }).catch((error: BusinessError) => {
    console.error(`promise error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.getFormsInfo

getFormsInfo(callback: AsyncCallback<Array<formInfo.FormInfo>>): void

Obtains the application's widget information on the device. This API uses an asynchronous callback to return the result. This API is applicable to scenarios such as widget management, debugging, and statistics collection. For example, you can use this API to view the configuration information of all widgets of an application or collect statistics on the number of widgets.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<Array<[formInfo.FormInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo#forminfo)>> | Yes | Callback used to return the information obtained. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1.Mandatory parameters are left unspecified; 2.Incorrect parameter types; 3.Parameter verification failed. |
| 16500050 | IPC connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |

**Example**

```
import { formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  formProvider.getFormsInfo((error, data) => {
    if (error) {
      console.error(`callback error, code: ${error.code}, message: ${error.message}`);
      return;
    }
    console.info(`formProvider getFormsInfo, data: ${JSON.stringify(data)}`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.getFormsInfo

getFormsInfo(filter: formInfo.FormInfoFilter, callback: AsyncCallback<Array<formInfo.FormInfo>>): void

Obtains the application's widget information that meets a filter criterion on the device. This API uses an asynchronous callback to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filter | [formInfo.FormInfoFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo#forminfofilter) | Yes | Filter criterion. |
| callback | AsyncCallback<Array<[formInfo.FormInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo)>> | Yes | Callback used to return the information obtained. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1.Mandatory parameters are left unspecified; 2.Incorrect parameter types; 3.Parameter verification failed. |
| 16500050 | IPC connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |

**Example**

```
import { formInfo, formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';

const filter: formInfo.FormInfoFilter = {
  // Obtain the widget information of the specified module.
  moduleName: 'entry'
};
try {
  formProvider.getFormsInfo(filter, (error, data) => {
    if (error) {
      console.error(`callback error, code: ${error.code}, message: ${error.message}`);
      return;
    }
    console.info(`formProvider getFormsInfo, data: ${JSON.stringify(data)}`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.getFormsInfo

getFormsInfo(filter?: formInfo.FormInfoFilter): Promise<Array<formInfo.FormInfo>>

Obtains information about widgets that meet the criteria of the current application. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filter | [formInfo.FormInfoFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo#forminfofilter) | No | Widget information filter, which is used to filter widget information based on specified conditions. Pass this parameter when you need to obtain widgets from a specific module or with a specific name. If you need to obtain all widget information, you can omit this parameter. When omitted, it defaults to empty and information about all widgets is returned. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<Array<[formInfo.FormInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo)>> | Promise used to return the information obtained. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1.Mandatory parameters are left unspecified; 2.Incorrect parameter types; 3.Parameter verification failed. |
| 16500050 | IPC connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |

**Example**

```
import { formInfo, formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';

const filter: formInfo.FormInfoFilter = {
  // Obtain the widget information of the specified module.
  moduleName: 'entry'
};
try {
  formProvider.getFormsInfo(filter).then((data: formInfo.FormInfo[]) => {
    console.info(`formProvider getFormsInfo, data: ${JSON.stringify(data)}`);
  }).catch((error: BusinessError) => {
    console.error(`promise error, code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.openFormEditAbility18+

openFormEditAbility(abilityName: string, formId: string, isMainPage?: boolean): void

Opens the widget editing page. This API is applicable to scenarios where users need to configure widget parameters, such as setting the content to be displayed, selecting data sources, and configuring the update frequency.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| abilityName | string | Yes | Ability name on the editing page. |
| formId | string | Yes | Widget ID. |
| isMainPage | boolean | No | Whether the page is the main editing page. - **true**: It is the main editing page, suitable for scenarios where the user is configuring the basic widget information for the first time. - **false**: It is not the main editing page, suitable for scenarios where the user is making detailed adjustments or advanced configurations. Default value: **true** (typically sufficient for the first-time widget editing). |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 801 | Capability not supported. The function openFormEditAbility cannot work correctly due to limited device capabilities. |
| 16500050 | IPC connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |
| 16501003 | The form cannot be operated by the current application. |
| 16501007 | Form is not trust. |

**Example**

```
import { formProvider } from '@kit.FormKit';

const TAG: string = 'FormEditDemo-Page] -->';

@Entry
@Component
struct Page {
  @State message: string = 'Hello World';

  aboutToAppear(): void {
    console.info(`${TAG} aboutToAppear.....`);
  }

  build() {
    RelativeContainer() {
      Text(this.message)
        .id('PageHelloWorld')
        .fontSize(50)
        .fontWeight(FontWeight.Bold)
        .alignRules({
          center: { anchor: '__container__', align: VerticalAlign.Top },
          middle: { anchor: '__container__', align: HorizontalAlign.Center }
        })
        .onClick(() => {
          console.info(`${TAG} onClick.....`);
          formProvider.openFormEditAbility('ability://EntryFormEditAbility', '1386529921');
        })
    }
    .height('100%')
    .width('100%')
  }
}
```

#### formProvider.closeFormEditAbility23+

closeFormEditAbility(isMainPage?: boolean): void

Closes the widget editing page. This API is applicable to scenarios where widget editing is complete or canceled. For example, a user closes the editing page after completing parameter configuration or cancels the editing operation.

**System capability**: SystemCapability.Ability.Form

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isMainPage | boolean | No | Whether to close the main editing page. - **true**: Closes the main editing page, suitable for scenarios where the main editing page needs to be closed after configuration is completed. - **false**: Closes a non-main editing page, suitable for scenarios with multi-level editing pages where the current non-main editing page needs to be closed. Default value: **true** (typically sufficient when closing the current editing page). |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 801 | Capability not supported due to limited device capabilities. |
| 16500050 | IPC connection error. |
| 16501015 | Cannot close the widget editing page opened by other apps. |

**Example**

```
import { formProvider } from '@kit.FormKit';

const TAG: string = 'FormEditDemo-Page] -->';

@Entry
@Component
struct Page {
  @State message: string = 'Hello World';

  aboutToAppear(): void {
    console.info(`${TAG} aboutToAppear.....`);
  }

  build() {
    RelativeContainer() {
      Text(this.message)
        .id('PageHelloWorld')
        .fontSize(50)
        .fontWeight(FontWeight.Bold)
        .alignRules({
          center: { anchor: '__container__', align: VerticalAlign.Top },
          middle: { anchor: '__container__', align: HorizontalAlign.Center }
        })
        .onClick(() => {
          console.info(`${TAG} onClick.....`);
          try {
            formProvider.closeFormEditAbility();
            console.info(`${TAG} close FormEditAbility success.`);
          } catch (error) {
            console.error(`${TAG} close FormEditAbility failed, code: ${error.code}, message: ${error.message}`);
          }
        })
    }
    .height('100%')
    .width('100%')
  }
}
```

#### formProvider.openFormManager18+

openFormManager(want: Want): void

Opens the Widget Manager page of the current application. This API is applicable to widget management scenarios, for example, previewing all widgets that can be added to the home screen, and adding widgets to Assistant·TODAY or the home screen.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.Ability.Form

**Device behavior differences**: This API returns error code [16501000](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form#section16501000-internal-function-error) if called on wearables.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | Parameter that must contain the following fields: **bundleName**: bundle name of widget. **abilityName**: ability name of the widget. **parameters**: - **ohos.extra.param.key.form_dimension**: [Widget dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo#formdimension). - **ohos.extra.param.key.form_name**: Widget name. - **ohos.extra.param.key.module_name**: module name of the widget. |

If **parameters** is not set or the specified widget does not exist, the default widget configured in [form_config.json](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#widget-configuration) is displayed by default.

**Error codes**

For details about the error codes, see [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 16500050 | IPC connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |

**Example**

```
import { formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { Want } from '@kit.AbilityKit';

const want: Want = {
  bundleName: 'com.example.formbutton',
  abilityName: 'EntryFormAbility',
  parameters: {
    'ohos.extra.param.key.form_dimension': 2,
    'ohos.extra.param.key.form_name': 'widget',
    'ohos.extra.param.key.module_name': 'entry'
  },
};
try {
  formProvider.openFormManager(want);
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.getPublishedFormInfoById(deprecated)

getPublishedFormInfoById(formId: string): Promise<formInfo.FormInfo>

Obtains the information of a specified widget that has been added to the home screen by the current application on the device. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 18.

This API is supported since API version 18 and deprecated since API version 20. You are advised to use [getPublishedRunningFormInfoById](#formprovidergetpublishedrunningforminfobyid20) instead.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| formId | string | Yes | Widget ID. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[formInfo.FormInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo#forminfo)> | Promise used to return the information obtained. |

**Error codes**

For details about the error codes, see [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 16500050 | IPC connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |

**Example**

```
import { formInfo, formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';

const formId: string = '388344236';
try {
  formProvider.getPublishedFormInfoById(formId).then((data: formInfo.FormInfo) => {
    console.info(`formProvider getPublishedFormInfoById, data: ${JSON.stringify(data)}`);
  }).catch((error: BusinessError) => {
    console.error(`promise error, code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.getPublishedFormInfos(deprecated)

getPublishedFormInfos(): Promise<Array<formInfo.FormInfo>>

Obtains the information of all widgets that has been added to the home screen by the current application on the device. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 18.

This API is supported since API version 18 and deprecated since API version 20. You are advised to use [getPublishedRunningFormInfos](#formprovidergetpublishedrunningforminfos20) instead.

**System capability**: SystemCapability.Ability.Form

**Return value**

| Type | Description |
| --- | --- |
| Promise<Array<[formInfo.FormInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo)>> | Promise used to return the information obtained. |

**Error codes**

For details about the error codes, see [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 16500050 | IPC connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |

**Example**

```
import { formInfo, formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  formProvider.getPublishedFormInfos().then((data: formInfo.FormInfo[]) => {
    console.info(`formProvider getPublishedFormInfos, data: ${JSON.stringify(data)}`);
  }).catch((error: BusinessError) => {
    console.error(`promise error, code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.requestOverflow20+

requestOverflow(formId: string, overflowInfo: formInfo.OverflowInfo): Promise<void>

Requests an animation. This API takes effect only for [scene-based widgets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#sceneanimationparams-field). This API uses a promise to return the result.

**Related methods**

- cancelOverflow(): cancels an interactive widget animation request. It is used to cancel an already initiated animation.

1. This API is unavailable in the power-saving mode and will return the error code 16501000.
2. If the device's thermal level reaches HOT and no tap event occurs, the API returns error code 16501000. If the thermal level reaches OVERHEATED, the API returns error code 16501000 in any case. For details about thermal level information, see ThermalLevel.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Device behavior differences:** This API is supported only on certain phone models. On unsupported devices, this API returns error code [801](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section801-api-not-supported).

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| formId | string | Yes | Widget ID. |
| overflowInfo | [formInfo.OverflowInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo#overflowinfo20) | Yes | Animation request parameter information. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 801 | Capability not supported.function requestOverflow can not work correctly due to limited device capabilities. |
| 16500050 | IPC connection error. |
| 16500060 | Service connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |
| 16501001 | The ID of the form to be operated does not exist. |
| 16501003 | The form cannot be operated by the current application. |
| 16501011 | The form cannot support this operation. |

**Example**

```
import { formInfo, formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';

let formId: string = '12400633174999288'; // formId of the widget. Use the actual form ID.
let overflowInfo: formInfo.OverflowInfo = {
  area: {
    left: -10,
    top: -10,
    width: 180,
    height: 180
  },
  duration: 1000,
  useDefaultAnimation: false,
};

try {
  formProvider.requestOverflow(formId, overflowInfo).then(() => {
    console.info('requestOverflow succeed.');
  }).catch((error: BusinessError) => {
    console.error(`promise error, code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.cancelOverflow20+

cancelOverflow(formId: string): Promise<void>

Cancels an animation. This API takes effect only for [scene-based widgets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#sceneanimationparams-field). This API uses a promise to return the result.

1. This API is unavailable in the power-saving mode and will return the error code 16501000.
2. If the device's thermal level reaches HOT and no tap event occurs, the API returns error code 16501000. If the thermal level reaches OVERHEATED, the API returns error code 16501000 in any case. For details about thermal level information, see ThermalLevel.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Device behavior differences:** This API is supported only on certain phone models. On unsupported devices, this API returns error code [801](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section801-api-not-supported).

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| formId | string | Yes | Widget ID. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 801 | Capability not supported.function cancelOverflow can not work correctly due to limited device capabilities. |
| 16500050 | IPC connection error. |
| 16500060 | Service connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |
| 16501001 | The ID of the form to be operated does not exist. |
| 16501003 | The form cannot be operated by the current application. |
| 16501011 | The form cannot support this operation. |

**Example**

```
import { formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';

let formId: string = '12400633174999288'; // formId of the widget. Use the actual form ID.

try {
  formProvider.cancelOverflow(formId).then(() => {
    console.info('cancelOverflow succeed.');
  }).catch((error: BusinessError) => {
    console.error(`promise error, code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.getFormRect20+

getFormRect(formId: string): Promise<formInfo.Rect>

Obtains the position and dimension of a widget. This API uses a promise to return the result. This API is applicable to scenarios where you need to obtain the position and dimensions of a widget on the screen, for example, for widget animation, position calibration, and layout calculation.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| formId | string | Yes | Widget ID. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[formInfo.Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo#rect20)> | Promise used to return the widget position relative to the upper-left corner of the screen and the widget dimensions. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 801 | Capability not supported. The getFormRect function cannot work correctly due to limited device capabilities. |
| 16500050 | IPC connection error. |
| 16500060 | Service connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |
| 16501001 | The ID of the form to be operated does not exist. |
| 16501003 | The form cannot be operated by the current application. |

**Example**

```
import { formInfo, formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';

let formId: string = '12400633174999288'; // formId of the widget. Use the actual form ID.

try {
  formProvider.getFormRect(formId).then((data: formInfo.Rect) => {
    console.info(`getFormRect succeed, data: ${JSON.stringify(data)}`);
  }).catch((error: BusinessError) => {
    console.error(`promise error, code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.getPublishedRunningFormInfoById20+

getPublishedRunningFormInfoById(formId: string): Promise<formInfo.RunningFormInfo>

Obtains the information of a specified widget that has been added to the home screen by the current application. This API uses a promise to return the result. This API is applicable to scenarios such as widget management and debugging, such as viewing the position and dimensions of a specified widget.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| formId | string | Yes | Widget ID. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[formInfo.RunningFormInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo#runningforminfo20)> | Promise used to return the information about the widgets that meet the requirements, including the widget name and dimension. |

**Error codes**

For details about the error codes, see [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 16500050 | IPC connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |
| 16501001 | The ID of the form to be operated does not exist. |
| 16501003 | The form cannot be operated by the current application. |

**Example**

```
import { formInfo, formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';

const formId: string = '388344236';

try {
  formProvider.getPublishedRunningFormInfoById(formId).then((data: formInfo.RunningFormInfo) => {
    console.info(`formProvider getPublishedRunningFormInfoById, data: ${JSON.stringify(data)}`);
  }).catch((error: BusinessError) => {
    console.error(`promise error, code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.getPublishedRunningFormInfos20+

getPublishedRunningFormInfos(): Promise<Array<formInfo.RunningFormInfo>>

Obtains information about all widgets that have been added to the home screen. This API uses a promise to return the result. This API is applicable to scenarios such as widget management, batch operations, and statistics collection, such as viewing information about all widgets that have been added to the home screen by an application, and updating the widget status in batches.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Ability.Form

**Return value**

| Type | Description |
| --- | --- |
| Promise<Array<[formInfo.RunningFormInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo#runningforminfo20)>> | Promise used to return the information about widgets that meet the requirements. |

**Error codes**

For details about the error codes, see [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 16500050 | IPC connection error. |
| 16500100 | Failed to obtain the configuration information. |
| 16501000 | An internal functional error occurred. |

**Example**

```
import { formInfo, formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  formProvider.getPublishedRunningFormInfos().then((data: formInfo.RunningFormInfo[]) => {
    console.info(`formProvider getPublishedRunningFormInfos, data: ${JSON.stringify(data)}`);
  }).catch((error: BusinessError) => {
    console.error(`promise error, code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.reloadForms22+

reloadForms(context: UIAbilityContext, moduleName: string, abilityName: string, formName: string): Promise<number>

For widgets with the same **moduleName**, **abilityName**, and **formName** in the current application, different widget IDs are allocated each time the widgets are added to the home screen. The widget provider can use this API to update these widgets in batches. Compared with the **reloadAllForms** API, this API can be used to update widgets with specific configurations, and is applicable to scenarios where only specific widgets need to be updated. The **reloadAllForms** API updates all widgets that have been added to the home screen by the current application, and is applicable to global refresh scenarios. This API is called in the main process of the application to notify the **FormExtension** process to perform batch updates, and can only be used within a [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability). This API uses a promise to return the result.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) | Yes | [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) context, which is used for app identity verification. |
| moduleName | string | Yes | Module name of the specified widget, which must be consistent with the module name configured in [form_config.json](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#fields-in-configuration-file). This parameter must be used together with **abilityName** and **formName**. The widget can be located only when all the three parameters match. |
| abilityName | string | Yes | Ability name of the specified widget, which must be consistent with the ability name configured in [form_config.json](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#fields-in-configuration-file). |
| formName | string | Yes | Name of the widget configured in [form_config.json](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#fields-in-configuration-file). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the number of widgets requested for update. |

**Error codes**

For details about the error codes, see [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 16501000 | An internal functional error occurred. |

**Example**

```
import { common } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { formProvider } from '@kit.FormKit';

try {
  // Obtain the context from the component and ensure that the return value of this.getUIContext().getHostContext() is UIAbilityContext.
  let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  // Replace the information with the actual widget information to be updated.
  let moduleName: string = 'entry';
  let abilityName: string = 'EntryFormAbility';
  let formName: string = 'formName';
  formProvider.reloadForms(context, moduleName, abilityName, formName).then((reloadNum: number) => {
    console.info(`reloadForms success, reload number: ${reloadNum}`);
  }).catch((error: BusinessError) => {
    console.error(`promise error, code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```

#### formProvider.reloadAllForms22+

reloadAllForms(context: UIAbilityContext): Promise<number>

Called in the main process of an application to notify the **FormExtension** process to perform a batch update of all widgets added to the home screen by the application. It can only be called within a [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) and uses a promise to return the result.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.Ability.Form

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) | Yes | [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) context, which is used for app identity verification. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the number of widgets requested for update. |

**Error codes**

For details about the error codes, see [Form Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-form).

| Error Code ID | Error Message |
| --- | --- |
| 16501000 | An internal functional error occurred. |

**Example**

```
import { common } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { formProvider } from '@kit.FormKit';

try {
  // Obtain the context from the component and ensure that the return value of this.getUIContext().getHostContext() is UIAbilityContext.
  let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  formProvider.reloadAllForms(context).then((reloadNum: number) => {
    console.info(`reloadAllForms success, reload number: ${reloadNum}`);
  }).catch((error: BusinessError) => {
    console.error(`promise error, code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  console.error(`catch error, code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
}
```
