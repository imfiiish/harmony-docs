---
title: "Changing the Value of ContentType Dynamically"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-intelligentfilling-amend
fileName: scenario-fusion-intelligentfilling-amend
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > SmartFill"
updated: "2026-12-02 11:48:56"
---
# Changing the Value of ContentType Dynamically

In form filling scenarios that involve real name registration, the form requires the input of an ID number or the number of another certificate. All certificate numbers use the same input box for fill-in. **ContentType.ID_CARD_NUMBER** currently supports suggestions and auto-filling only for ID card numbers. To support other certificates, you need to dynamically change the value of **ContentType** based on your needs.

#### Display Effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/OSzkyDwRTS2ZpmMjGT-eMg/en-us_image_0000002828550525.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=99176933EB028FC2FDFE4698A9D4A445B2106A90DE16C342C9947538EFBB9849)

#### Sample Code

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { autoFillManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct SmartFill {
  // Value of ContentType that corresponds to the certificate number input component. In this case, ContentType is set to the value corresponding to the ID card number type by default.
  @State type: ContentType | undefined = ContentType.ID_CARD_NUMBER;
  @State isClicked: boolean = false;

  build() {
// ...
      Column({ space: 5 }) {
        Row() {
          Text('ID type:').textAlign(TextAlign.End).width('25%')
          Select([{ value: 'ID card' }, { value: 'Exit-Entry Permit for Travelling to and from Hong Kong and Macao' }, { value: 'Passport' }])
            .width('75%')
            .selected(0)
            .value('ID card')
            .onSelect((index: number, value: string) => {
              // When a user selects the ID type, change the value of ContentType for the certificate number input component.
              hilog.info(0x0000, 'testTag', 'Select item changed, value: ' + value + ', index: ' + index);
              if (value === 'ID card') {
                this.type = ContentType.ID_CARD_NUMBER;
              } else if (value === 'passport') {
                this.type = ContentType.PASSPORT_NUMBER;
              } else if (value === 'EEP') {
                this.type = undefined;
              }
              hilog.info(0x0000, 'testTag', 'ContentType changed, current type: ' + this.type);
            })
        }

        Row() {
          Text('Name:').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(ContentType.PERSON_FULL_NAME)
        }

        Row() {
          Text('Mobile number:').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(ContentType.PHONE_NUMBER)
        }

        Row() {
          Text('Certificate number').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(this.type)
        }

        Button('Save')
          .onClick(() => {
            if (!this.isClicked) {
              // Save historical form input actively.
              try {
                autoFillManager.requestAutoSave(this.getUIContext());
              } catch (err) {
                let e: BusinessError = err as BusinessError;
                hilog.error(0x0000, 'testTag', 'error: %{public}d %{public}s', e.code, e.message);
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
