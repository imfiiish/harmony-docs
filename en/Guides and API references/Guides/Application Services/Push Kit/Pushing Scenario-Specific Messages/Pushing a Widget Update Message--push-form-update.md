---
title: "Pushing a Widget Update Message"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-form-update
fileName: push-form-update
lang: en
section: "Guides and API references > Guides > Application Services > Push Kit > Pushing Scenario-Specific Messages"
updated: "2026-12-02 11:48:56"
---
# Pushing a Widget Update Message

#### Use Cases

Our smartphones have become all-in-one devices for everything from shopping to streaming. However, the constant need to open and close apps for simple tasks can be a frustrating user experience. To solve this problem, HarmonyOS provides [Form Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/form-kit) for you to develop widgets that can display important information or operations specific to an app, so that users can directly access a desired app service, without the need to open the app first.

Push Kit helps make user experience even better by allowing you to update your widget content in real time. After integrating Push Kit, your app can obtain a push token and push updated widget content via widget update messages at the right moment to engage users.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/eKe_lwMSSYqcXtcJrfWNFw/en-us_image_0000002828670423.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C9D54556BCAE292414179AA299E07D92CF240CC75955B7D9CB3242522E3EA28)

#### Constraints

The function of widget update messages supports phones, tablets, and PCs/2-in-1 devices. Support for wearables and TVs is available starting from API version 6.1.0(23), and for cars starting from API version 26.0.1.

#### Frequency Control

**During the debugging phase**, the maximum number of test messages that can be pushed for each project every day is 1000. To send test messages, you need to set [testMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#pushoptions) to **true**.

**After formal release**, the total number of messages that each app can push to a single device each day is subject to the [device-based message frequency control policy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-msg-freq-control#device-based-message-frequency-control). The message sending frequency is governed based on service scenarios and traffic. In cases where message sending is unnecessary or unreasonable, frequency limits will be applied.

The update limits are set on the single widget basis. The number of update messages allowed for a single service widget is determined by the app category. For details about the frequency control rules, please refer to [Push Updates for ArkTS Widgets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-update-by-push).

Regardless of whether it is a test message or a formal message, a widget update message can carry only one push token per push.

#### Development Procedure

#### Developing a Widget

Before pushing widget update messages, you need to complete widget development locally.

1. Create a local service widget by referring to [Creating an ArkTS Widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-creation).
2. Set the **dataProxyEnabled** field to **true** in **src/main/resources/base/profile/form_config.json** at the module level to enable the proxy-based widget update function.
  ```
  {
    "forms": [
      {
        "name": "widget",
        "src": "./ets/widget/pages/WidgetCard.ets",
        "uiSyntax": "arkts",
        "window": {
          "designWidth": 720,
          "autoDesignWidth": true
        },
        "colorMode": "auto",
        "isDefault": true,
        "updateEnabled": true,
        "updateDuration": 1,
        "scheduledUpdateTime": "10:30",
        "defaultDimension": "2*2",
        "supportDimensions": ["2*2"],
        "dataProxyEnabled": true
      }
    ]
  }
  ```
3. Obtain **formId** in the [onAddForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability#formextensionabilityonaddform)() method of the widget lifecycle management file (**EntryFormAbility** is used as an example), and define the fields to be updated in the widget page file (**WidgetCard** is used as an example) and the fields to be updated through Push Kit. The following code uses fields **textKey** and **imageKey** as examples:
  ```
  import { formBindingData, FormExtensionAbility, formInfo } from '@kit.FormKit';
  import { Want } from '@kit.AbilityKit';
  // ...
  
  export default class EntryFormAbility extends FormExtensionAbility {
    onAddForm(want: Want): formBindingData.FormBindingData {
      // Obtain formId.
      const formId = want.parameters![formInfo.FormParam.IDENTITY_KEY] as string;
      // ...
      // Define the fields to be updated in WidgetCard.
      class CreateFormData {
        public formId: string = '';
        public textKey: string = '';
        public imageKey: string = '';
      }
  
      const obj: CreateFormData = {
        formId: formId,
        textKey: 'Default text',
        imageKey: ''
      }
      const bindingData: formBindingData.FormBindingData = formBindingData.createFormBindingData(obj);
  
      // Define the fields to be updated through Push Kit. The key of each field must be defined in bindingData.
      const textKey: formBindingData.ProxyData = {
        key: 'textKey',
        subscriberId: formId
      };
      const imageKey: formBindingData.ProxyData = {
        key: 'imageKey',
        subscriberId: formId
      };
      bindingData.proxies = [textKey, imageKey];
      return bindingData;
    }
  
    // ...
  }
  ```
4. Create [LocalStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage) variables in the widget page file (**src/main/ets/widget/pages/WidgetCard.ets** is used as an example), and bind them to the [@Entry](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#entry) decorator. Use the [@LocalStorageProp](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#localstorageprop) decorator to create key-value pairs for the variables.
  In this section, three variables, **formId**, **text**, and **image** are created, corresponding to keys **formId**, **textKey**, and **imageKey** respectively. Note that **image** in the widget page layout indicates the **Image** component. Any variable transferred by the **Image** component must start with **memory://**.
  ```
  // Define LocalStorage that stores the page-level UI state.
  const storage = new LocalStorage();
  
  // Complete binding.
  @Entry(storage)
  @Component
  struct WidgetCard {
    @LocalStorageProp('formId') formId: string = '';
    @LocalStorageProp('textKey') text: string = '';
    @LocalStorageProp('imageKey') image: string = '';
  
    build() {
      Flex({ direction: FlexDirection.Column }) {
        Row() {
          Text() {
            // Span is a subcomponent of the Text component and is used to display the inline text.
            Span('formID:')
            Span(this.formId)
          }
          .fontSize(10)
        }
  
        Row() {
          Text() {
            Span('Text:')
            Span(this.text)
          }
          .fontSize(10)
        }
  
        Row() {
          if (this.image) {
            Image('memory://' + this.image).height(80)
          }
        }
      }
      .padding(10)
      .onClick(() => {
        postCardAction(this, {
          action: 'router',
          abilityName: 'MainAbility', // Set this parameter to the actual ability name of the app.
        });
      })
    }
  }
  ```

#### Pushing a Widget Update Message

1. [Obtain a push token](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-get-token).
2. (Optional) Report information such as **formId** and **pushToken** to your app server in order to send a widget update message to your app.
  ```
  // The pseudo-code is as follows:
  import { Want } from '@kit.AbilityKit';
  import { pushService } from '@kit.PushKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { formInfo } from '@kit.FormKit';
  
  const DOMAIN = 0x0000;
  
  async function saveFormInfo(want: Want): Promise<void> {
    try {
      const formId = want.parameters![formInfo.FormParam.IDENTITY_KEY] as string;
      const moduleName = want.moduleName;
      const abilityName = want.abilityName;
      const formName = want.parameters![formInfo.FormParam.NAME_KEY] as string;
      const pushToken: string = await pushService.getToken();
  
      // Report formId, moduleName, abilityName, formName, and pushToken to the app server.
    } catch (err) {
      let e: BusinessError = err as BusinessError;
      hilog.error(DOMAIN, 'testTag', 'Failed to save form info: %{public}d %{public}s', e.code, e.message);
    }
  }
  ```
3. Call the REST API provided by Push Kit on your app server to push a widget update message. For details, please refer to the [function description for the API used to push scenario-specific messages](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-intro). The following is a request example:
  ```
  // Request URL
  POST "https://push-api.cloud.huawei.com/v3/[projectId]/messages:send"
  
  // Request header
  Content-Type: application/json
  Authorization: Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---****
  push-type: 1
  
  // Request body
  {
      "payload": {
      "moduleName": "entry",
      "abilityName": "EntryFormAbility",
      "formName": "widget",
      "formId": 423434262,
      "version": 123456,
      "formData": {
        "textKey": "Text to be updated"
      },
      "images": [
        {
          "keyName": "imageKey",
          "url": "https://***.png",
          "require": 1
        }
      ]
    },
    "target": {
      "token": [
        "MAMzLg**********lPW"
      ]
    },
    "pushOptions": {
       "testMessage": true
    }
  }
  ```
  - **[projectId]**: project ID. To obtain the value, sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Development and services**, click the desired project, and go to **Project settings**.
  - **Authorization**: a character string in JWT format. Obtain the value by referring to [Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-struct#request-header).
  - **push-type**: The value **1** indicates the service widget update message type.
  - **moduleName**: value of **name** in the **module** section in **src/main/module.json5** at the module level.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/tojyA3WNQ6mlP8SJIjz4_g/en-us_image_0000002800270534.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=37A7AC8DE5A3E2D1248E0CABDEE9B71FD985079DF68C625A1933731C2E804100)
  - **abilityName**: ability name of the service widget in the **extensionAbilities** section in **src/main/module.json5** at the module level.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/s59-fAksQE6VVVwAKOf0yQ/en-us_image_0000002800110600.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD29CA33CBB499EEDDF6987FABE4C17C4351B3A8CFD0E5B93B3065DAA107FBDB)
  - **formName**: name of the service widget in the **forms** section in **src/main/resources/base/profile/form_config.json** at the module level. The following figure uses the widget configuration file **form_config** as an example.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/2MW_kKhtQ92gAS6v0M0Nxw/en-us_image_0000002828550493.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F51CC9B20486EE394A5E241D33A3BB5814FD2D8936939BD31BF65969D104F85)
  - **version**: version number of the current widget update message. A new message must have a **higher** version number than the current message. Otherwise, the update will fail. For details, please refer to [version](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#formupdatepayload-widget-update-message).
  - **formId**: instance ID of a service widget, which is obtained when the [onAddForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability#formextensionabilityonaddform)() method is called (a user adds the widget to the home screen). The maximum value is **231-1**.
  - **formData**: service data of the service widget to be updated. The data comes from the declarative paradigm component name in **src/main/ets/widget/pages/WidgetCard.ets** at the module level. The following figure uses the widget page file **WidgetCard** as an example.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/zOwdcPc3TU28fQDAA3Z80A/en-us_image_0000002828670425.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B19A794CFEC4B052F796825FA13E51BB5A7E46893B6BE9D06791126AC4C7666)
  - **images**: image data in the service data of the service widget to be updated. **keyName** indicates the key value of the image control in the widget, and **url** indicates the image URL. The following figure uses the widget page file **WidgetCard** as an example.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/r-KmUxUAT8GSDcmul3rQjA/en-us_image_0000002800270536.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=0837A611808C207CF32D2E2D7D73F0160C63AFC8660B8EE05E461F38E45EBE96)
    Do not push images that contain sensitive content.
    The supported image formats are PNG, JPG, JPEG, and WEBP. The image size cannot exceed 512 KB. Images exceeding this limit will not be displayed.
  - **require**: image update control policy. The value **0** indicates that only text is updated if the image fails to be downloaded, and **1** indicates that the widget is not updated if the image fails to be downloaded.
  - **token**: push token. Obtain the value by referring to [Obtaining a Push Token](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-get-token).
  - **testMessage** (optional): indicates whether a message is a test message. The value **true** indicates a test message. In each project, a maximum of 1000 test messages can be sent every day. Each push can carry only one token. For details, please refer to [testMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#pushoptions).
