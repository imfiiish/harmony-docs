---
title: "Integrating the Global Color Picker"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pen-image-feature-picker
fileName: pen-image-feature-picker
lang: en
section: "Guides and API references > Guides > System > Hardware > Pen Kit > Handwriting Feature Development"
updated: "2026-12-02 11:53:16"
---
# Integrating the Global Color Picker

After the global color picker is integrated, you can use your finger or stylus to pick up an onscreen color after you lift the finger or stylus. The image information corresponding to the color value is generated.

#### Use Case

Uses the global color picker in the app. The effect is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/MZphfLvLRouBUqXQewsa5g/en-us_image_0000002800269856.png?HW-CC-KV=V1&HW-CC-Date=20261205T130442Z&HW-CC-Expire=31536000000&HW-CC-Sign=63BEA9D64D2E30E578BE0C6E3148D52E1D0D85A1D82421DC86CA4E2C630F4AA9)

The color value and color gamut of the selected position on the screen can be obtained.

#### Constraints

- The global color picker capability supports tablets and PCs/2-in-1 devices. Starting from version 5.1.1(19), phones are also supported.
- A stylus-compatible device is required to use the global color picker capability.

#### API Description

| Class | API | Description |
| --- | --- | --- |
| [imageFeaturePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker) | [pickForResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker#pickforresult)(x?:number, y?:number):Promise<[PickedColorInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker#pickedcolorinfo)> | Starts the color picker. The color value is not displayed when the color picker is moved. This API requires stylus support. If a device does not support a stylus, the color picker cannot be started. |

#### Development Procedure

1. Import required modules.
  ```
  import { imageFeaturePicker } from '@kit.Penkit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Index {
    @State message: string = 'Hello World';
  
    build() {
      Stack({ alignContent: Alignment.Center }) {
        Column() {
          Row() {
            Button() {
              Text('Call GlobalColorPicker from ets side')
                .fontSize(18)
                .fontWeight(FontWeight.Normal)
            }
            .width('50%')
            .height('60vp')
            .align(Alignment.Center)
            .onClick((event) => {
              // displayX and displayY indicate the coordinates on the screen where the touch event occurs.
              imageFeaturePicker.pickForResult(event.displayX, event.displayY)
                .then((colorInfo: imageFeaturePicker.PickedColorInfo) => {
                  if (colorInfo) {
                    console.info('colorInfo=' + JSON.stringify(colorInfo));
                  }
                }).catch((err: BusinessError) => {
                console.error(`pickForResult failed. Code is ${err.code}, message is ${err.message}`);
              })
            })
          }
        }
        .align(Alignment.Center)
      }
      .width('100%')
      .height('100%')
    }
  }
  ```
