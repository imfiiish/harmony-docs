---
title: "ArkTS Transparent Widget"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-transparent-backplate-form-development
fileName: arkts-ui-transparent-backplate-form-development
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended) > ArkTS Widget Provider Development"
updated: "2026-12-02 11:51:14"
---
# ArkTS Transparent Widget

Starting from API version 22, Form Kit provides the capability of transparent widgets, meeting the requirements for more diversified and aesthetically pleasing UI design.

The actual effect is subject to the running on a real device. Currently, the DevEco Studio previewer is not supported.

#### Constraints

1. The non-transparent area must be greater than or equal to 10%. It is not allowed to have a large area of full transparency, which may cause users to mistakenly think that there is no UI design or implementation of the widget in this area.
2. To ensure that the widget content and text are clearly visible, you are advised to display the text in the recommended color value provided by the system when the widget is added.

#### Preparations

#### Applying for the Open Capability of Transparent Widgets

The transparent widgets are only used in scenarios that comply with the UI specifications and are declared to be used. Therefore, malicious designs that hide the widget display or function buttons from users are not allowed. As such, you need to apply for the open capability to release the widgets.

Therefore, you must use [manual signing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual) during app debugging or release, and [create a HarmonyOS app](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506) when [requesting a profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278). When creating an app, refer to the following guide to grant the app access to the open capability.

1. Sign in to AppGallery Connect and click **Development and services**.
2. Find your target project in the project list and click the desired app or atomic service.
3. On the open capability management page, click the application button corresponding to the transparent widgets.
4. In the **New request** window that is displayed, enter the request information and click **Submit**. Reason: This field is mandatory. It includes the introduction, application scenario, and purpose of the widget. The value contains a maximum of 256 characters. Upload Attachment: This field is mandatory. You can upload only one attachment, which is the UI design description material of the corresponding widget. The size of the attachment cannot exceed 500 MB. An attachment can be a Word file, Excel file, image, video, or compressed package.
5. On the **Manage open capabilities** page displayed, the original **Request** button changes to **Requesting**. You will receive the request result in one to three working days.
6. After the request is approved, the interaction center will send a notification to you, and **Requesting** will change to a dimmed **Request** button.
7. After the capability is approved, toggle on the widget switch and tap **Save** in the upper-right corner. After completing the preceding operations, your app has successfully integrated the required capability.

#### Development Procedure

The following is an example to implement the transparent widget function.

1. [Create a widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-creation).
2. Configure the transparent background capability.
  In the form_config.json configuration file, the transparencyEnabled field must be set to true for the transparent widget. For details, see [Fields in Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#fields-in-configuration-file).
  ```
  // entry/src/main/resources/base/profile/form_config.json
  
  {
    "forms": [
      {
          "name": "widget",
          "displayName": "$string:widget_display_name",
          "description": "$string:widget_desc",
          "src": "./ets/widget/pages/WidgetCard.ets",
          "uiSyntax": "arkts",
          "window": {
              "designWidth": 720,
              "autoDesignWidth": true
          },
          "isDynamic": true,
          "isDefault": true,
          "updateEnabled": false,
          "scheduledUpdateTime": "10:30",
          "updateDuration": 1,
          "defaultDimension": "2*2",
          "transparencyEnabled": true,
          "supportDimensions": [
              "2*2"
          ]
      }
    ]
  }
  ```
3. Set the font color inversion of the transparent widget.
  In the layout file of the WidgetCard.ets widget, implement the setting of the text color inversion for the default widget.
  ```
  // entry/src/main/ets/widget/pages/WidgetCard.ets
  const TAG: string = 'WidgetCard';
  
  @Entry
  @Component
  export struct WidgetCard {
    readonly title: string = 'Third-party transparent widgets whose form_config is set to true';
    readonly actionType: string = 'router';
    readonly abilityName: string = 'EntryAbility';
    readonly message: string = 'add detail';
    readonly fullWidthPercent: string = '100%';
    readonly fullHeightPercent: string = '100%';
  
    // Obtain the color inversion information.
    @LocalStorageProp('textColor') @Watch('getTextColor') textColor: string = '#00ff00';
  
    build() {
      Row() {
        Column() {
          Text(this.title)
            .fontSize('20vp')
            .fontWeight(FontWeight.Medium)
            .fontColor(this.textColor)
        }
        .width(this.fullWidthPercent)
      }
      .height(this.fullHeightPercent)
      .backgroundColor(Color.Transparent)
      .onClick(() => {
        postCardAction(this, {
          action: this.actionType,
          abilityName: this.abilityName,
          params: {
            message: this.message
          }
        });
      })
    }
  
    private getTextColor(): void {
      console.info(TAG, `this.textColor = ${this.textColor}`);
    }
  }
  ```
  In the EntryFormAbility.ets file of the widget ability lifecycle, update the text color.
  ```
  // entry/src/main/ets/entryformability/EntryFormAbility.ets
  import { formBindingData, FormExtensionAbility, formInfo, formProvider } from '@kit.FormKit';
  import { Want } from '@kit.AbilityKit';
  
  const TAG: string = 'ServiceEntryFormAbility';
  
  export default class EntryFormAbility extends FormExtensionAbility {
    onAddForm(want: Want) {
      console.info(TAG, 'onAddForm', JSON.stringify(want));
      let textColor: string = '#707070';
      let formData: Record<string, string> = {};
      if (want && want.parameters) {
        // Obtain the inverted color information.
        let testColorJsonStr = want.parameters[formInfo.FormParam.HOST_BG_INVERSE_COLOR_KEY] as TextColor;
        if (!testColorJsonStr) {
          console.error(TAG, `no host_bg_inverse_color in want parameters`);
        } else {
          textColor = testColorJsonStr.mTextColor;
          formData['textColor'] = textColor;
        }
      }
  
      return formBindingData.createFormBindingData(formData);
    }
  
    onCastToNormalForm(formId: string) {}
  
    onUpdateForm(formId: string, wantParams?: Record<string, Object>) {
      console.info(TAG, 'onUpdateForm', JSON.stringify(wantParams));
      let textColor: string = '#707070';
      if (wantParams) {
        let testColorJsonStr = wantParams[formInfo.FormParam.HOST_BG_INVERSE_COLOR_KEY] as TextColor;
        console.info(TAG, `onUpdate typeof testColorJsonStr = ${JSON.stringify(testColorJsonStr)}`);
        // Obtain the color inversion information.
        if (!testColorJsonStr) {
          console.error(TAG, `no host_bg_inverse_color in wantParams parameters`);
          return;
        } else {
          textColor = testColorJsonStr.mTextColor;
        }
      }
  
      let formMsg: Record<string, string> = {
        'textColor': textColor
      };
  
      let formData: formBindingData.FormBindingData = formBindingData.createFormBindingData(formMsg);
      formProvider.updateForm(formId, formData).then((succ) => {
        console.info(TAG,`succ = ${JSON.stringify(succ)}`);
      }).catch((fail :Error) => {
        console.info(TAG,`err = ${JSON.stringify(fail)}`);
      })
  
    }
  
    onFormEvent(formId: string, message: string) {}
  
    onRemoveForm(formId: string) {}
  
    onAcquireFormState(want: Want) {
      return formInfo.FormState.READY;
    }
  }
  
  interface  TextColor {
    mTextColor: string;
    mWallpaperType: number;
  }
  ```
4. During application debugging or release, perform [manual signing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual) and then run the application.
5. You can click Add to Home Screen on the widget management page in the widget center. The newly added transparent widget is displayed on the home screen.
