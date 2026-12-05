---
title: "Typical Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-introduction-typical-scenario
fileName: scenario-fusion-introduction-typical-scenario
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > SmartFill"
updated: "2026-12-02 11:48:47"
---
# Typical Scenarios

The following shows two typical application scenarios of SmartFill.

#### Identity Verification for Ticket Purchase

Example 1: The function can intelligently recognize content on the clipboard to facilitate one-tap copy and one-tap filling.

Currently, only Chinese names and addresses are supported for suggestions based on clipboard content.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/cfvBJnigRYOlytuzKYIc1Q/en-us_image_0000002828550523.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=010522B2C8FDCFA4A70E5362D231FA795EC55DB8B6C7EA44357E85B78ED64289)

Example 2: The function can intelligently match information in data sources such as recent forms and Account Kit based on current user input to implement one-tap information filling.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/AMEHlTepQ_ifR0QuhKKcrA/en-us_image_0000002828670455.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB91B7685FA6CF21B27EABBAF2B57EA8FC9F396C4C33A6514120D2E52790C556)

#### Shipping Address Filling

Example 1: The function can intelligently recognize content on the clipboard to facilitate one-tap copy and one-tap filling.

Currently, only Chinese names and addresses are supported for suggestions based on clipboard content.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/4BY9OnniTJGiu29z7jqqSQ/en-us_image_0000002800270566.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DBE70B411D8899ECE2181A6BBC5384B105A4A8A2BF6802EA3D93921CB25A16A)

Example 2: The function can intelligently match information in data sources such as recent forms and Account Kit based on current user input to implement one-tap information filling.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/_CkVdgTXRryXBz2tu5Ljvw/en-us_image_0000002800110632.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=88486D15C61A4F1D52D08B3B1DD7F7CB97AB921BFABD8D9F7FD42A8FB56E02A1)

#### Sample Code

```
import { autoFillManager } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct SmartFill {
  @State isClicked: boolean = false;

  build() {
// ...

      Column({ space: 5 }) {
        Row() {
          Text('Nickname:').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(ContentType.NICKNAME).selectionMenuHidden(true)
        }

        Row() {
          Text('Name:').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(ContentType.PERSON_FULL_NAME).selectionMenuHidden(true)
        }

        Row() {
          Text('Mobile number:').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(ContentType.PHONE_NUMBER).selectionMenuHidden(true)
        }

        Row() {
          Text('Email:').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(ContentType.EMAIL_ADDRESS).selectionMenuHidden(true)
        }

        Row() {
          Text('ID No.:').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(ContentType.ID_CARD_NUMBER).selectionMenuHidden(true)
        }

        Row() {
          Text('Address:').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(ContentType.FORMAT_ADDRESS).selectionMenuHidden(true)
        }

        Button('Save')
          .onClick(() => {
            if (!this.isClicked) {
              // Save historical form input actively.
              try {
                autoFillManager.requestAutoSave(this.getUIContext());
              } catch (err) {
                let e: BusinessError = err as BusinessError;
                hilog.error(0x0000, 'DemoTest', 'error: %{public}d %{public}s', e.code, e.message);
              }
              this.isClicked = true;
              // Set a timeout period to prevent saving historical form input repeatedly.
              setTimeout(() => {
                this.isClicked = false;
              }, 1000);
              // Or switch to another page through routing to trigger the saving of historical form input.
              this.getUIContext().getRouter().pushUrl({
                url: 'pages/xxxxxx'
              });
            }
          })
          .width('50%')
      }
      .alignItems(HorizontalAlign.Center)
      .height('100%')
      .width('100%')
// ...
  }
}
```

- SmartFill saves input when a user switches pages or manually triggers form saving.
- The clipboard text recognition function has achieved an accuracy of over 90%. Nonetheless, recognition errors may still occur in some scenarios. To ensure the accuracy of form filling, it is recommended that enhanced checks be used at key points, including:
  1. Format check: automatically checks and corrects the input format.
  2. Input confirmation: asks users to confirm automatically filled information via a pop-up to prevent errors.
- If you have provided your own filling suggestion function via pop-ups, you are advised to set the [enableAutoFill](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#enableautofill11) attribute of involved input components to false so the SmartFill function does not conflict with yours.
