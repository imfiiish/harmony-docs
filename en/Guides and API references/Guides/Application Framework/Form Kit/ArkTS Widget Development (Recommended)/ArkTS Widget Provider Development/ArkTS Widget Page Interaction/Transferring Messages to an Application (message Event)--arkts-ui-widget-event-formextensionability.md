---
title: "Transferring Messages to an Application (message Event)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-event-formextensionability
fileName: arkts-ui-widget-event-formextensionability
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended) > ArkTS Widget Provider Development > ArkTS Widget Page Interaction"
updated: "2026-12-02 11:51:53"
---
# Transferring Messages to an Application (message Event)

On the widget page, you can trigger a message event via the [postCardAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-postcardaction#postcardaction-1) API to launch the [FormExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability). The FormExtensionAbility then notifies the application through the [onFormEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability#formextensionabilityonformevent) callback. This process enables the functionality of passing messages to the application after a widget is touched. Subsequently, the FormExtensionAbility refreshes the widget content. Below is a simple example.

This topic describes development for dynamic widgets. For static widgets, see [FormLink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-formlink).

- On the widget page, register the **onClick** event callback of the button and call the **postCardAction** API in the callback to trigger the message event to start the FormExtensionAbility. Use [LocalStorageProp](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#localstorageprop) to decorate the widget data to be updated.
  ```
  // entry/src/main/ets/updatebymessage/pages/UpdateByMessageCard.ets
  let storageUpdateByMsg = new LocalStorage();
  
  @Entry(storageUpdateByMsg)
  @Component
  struct UpdateByMessageCard {
    // Replace $r('app.string.default_title') and $r('app.string.DescriptionDefault') with the resource files you use.
    @LocalStorageProp('title') title: ResourceStr = $r('app.string.default_title');
    @LocalStorageProp('detail') detail: ResourceStr = $r('app.string.DescriptionDefault');
  
    build() {
      Column() {
        Column() {
          Text(this.title)
            .fontColor('#FFFFFF')
            .opacity(0.9)
            .fontSize(14)
            .margin({ top: '8%', left: '10%' })
          Text(this.detail)
            .fontColor('#FFFFFF')
            .opacity(0.6)
            .fontSize(12)
            .margin({ top: '5%', left: '10%' })
        }.width('100%').height('50%')
        .alignItems(HorizontalAlign.Start)
  
        Row() {
          // ...
          Button() {
            // Replace $r('app.string.update') with the resource file you use.
            Text($r('app.string.update'))
              .fontColor('#45A6F4')
              .fontSize(12)
          }
          .width(120)
          .height(32)
          .margin({ top: '30%', bottom: '10%' })
          .backgroundColor('#FFFFFF')
          .borderRadius(16)
          .onClick(() => {
            postCardAction(this, {
              action: 'message',
              params: { msgTest: 'messageEvent' }
            });
          })
        }.width('100%').height('40%')
        .justifyContent(FlexAlign.Center)
      }
      .width('100%')
      .height('100%')
      .alignItems(HorizontalAlign.Start)
      // Replace $r('app.media.CardEvent') with the resource file you use.
      .backgroundImage($r('app.media.CardEvent'))
      .backgroundImageSize(ImageSize.Cover)
    }
  }
  ```
- Import related modules to **EntryFormAbility.ets**.
  ```
  // entry/src/main/ets/entryformability/EntryFormAbility.ts
  import { formBindingData, FormExtensionAbility, formProvider } from '@kit.FormKit';
  import { Configuration, Want } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
- Call the [updateForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formprovider#formproviderupdateform) API to update the widget in the **onFormEvent** callback of the FormExtensionAbility.
  ```
  // entry/src/main/ets/entryformability/EntryFormAbility.ts
  const TAG: string = 'EntryFormAbility';
  const DOMAIN_NUMBER: number = 0xFF00;
  
  export default class EntryFormAbility extends FormExtensionAbility {
    // ...
    onFormEvent(formId: string, message: string): void {
      // If the widget supports event triggering, override this method and implement the trigger.
      hilog.info(DOMAIN_NUMBER, TAG, `FormAbility onFormEvent, formId = ${formId}, message: ${message}`);
  
      class FormDataClass {
        title: string = 'Title Update.'; // It matches the widget layout.
        detail: string = 'Description update success.'; // It matches the widget layout.
      }
  
      // Replace it with the actual widget data.
      let formData = new FormDataClass();
      let formInfo: formBindingData.FormBindingData = formBindingData.createFormBindingData(formData);
      formProvider.updateForm(formId, formInfo).then(() => {
        hilog.info(DOMAIN_NUMBER, TAG, 'FormAbility updateForm success.');
      }).catch((error: BusinessError) => {
        hilog.error(DOMAIN_NUMBER, TAG, `Operation updateForm failed. Cause: ${JSON.stringify(error)}`);
      });
    }
  
    // ...
  }
  ```
  The figure below shows the effect.
  | Initial State | Tap to Refresh |
  | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/MfFzYBO4TeGzsm0snIyRcA/en-us_image_0000002800269630.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=F37333804000310F19366DE26153F078220D5ACF3513A8E0A850047435838D97) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/5BtbUKm0T4mbmhH4DyuhkA/en-us_image_0000002800109694.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DEAC8B7A6DE8AF5D15B123171C2ED3ADBE732004FFDBAC1D9E4C6BA06DE6349) |
