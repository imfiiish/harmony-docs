---
title: "Dialog Mask Control"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-dialog-mask
fileName: arkts-dialog-mask
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Popup Windows > Dialog Boxes (Dialog)"
updated: "2026-12-02 11:52:09"
---
# Dialog Mask Control

You can customize not only the content of dialogs but also their mask behavior. This topic introduces ArkUI's dialog mask control capabilities, including dismiss-on-click behavior, mask area, mask color, and mask animations.

#### Constraints

ArkUI provides various dialog types with different mask customization capabilities as detailed below.

| API & Component | autoCancel | maskRect | isModal | immersiveMode |
| --- | --- | --- | --- | --- |
| [openCustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-uicontext-custom-dialog) | Supported | Supported | Supported | Supported |
| [openCustomDialogWithController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#opencustomdialogwithcontroller18) | Supported | Supported | Supported | Supported |
| [presentCustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#presentcustomdialog18) | Supported | Supported | Supported | Supported |
| [updateCustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#updatecustomdialog12) | Supported | Not supported | Not supported | Not supported |
| [CustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-custom-dialog) | Supported | Supported | Supported | Supported |
| [showDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#showdialog) | Not supported | Supported | Supported | Supported |
| [showAlertDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showalertdialog) | Supported | Supported | Supported | Supported |
| [showActionSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showactionsheet) | Supported | Supported | Supported | Supported |
| [showActionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#showactionmenu11) | Not supported | Not supported | Supported | Supported |
| [showDatePickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showdatepickerdialog) | Not supported | Supported | Not supported | Not supported |
| [CalendarPickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-calendarpicker-dialog) | Not supported | Not supported | Not supported | Not supported |
| [showTimePickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showtimepickerdialog) | Not supported | Supported | Not supported | Not supported |
| [showTextPickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showtextpickerdialog) | Not supported | Supported | Not supported | Not supported |

- **autoCancel**: controls whether clicking the mask dismisses the dialog.
- **maskRect**: customizes the mask size and position. Events within the mask area are blocked.
- **isModal**: specifies whether the dialog is a modal. Non-modal dialogs have no mask and allow background interactions, while modal dialogs have a mask and block background interactions.
- **immersiveMode** (supported since API version 15): extends the mask to the status and navigation bars when **levelMode** is set to **LevelMode.EMBEDDED**.

| API & Component | maskColor | transition | maskTransition |
| --- | --- | --- | --- |
| [openCustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-uicontext-custom-dialog) | Supported | Supported | Supported |
| [openCustomDialogWithController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#opencustomdialogwithcontroller18) | Supported | Supported | Supported |
| [presentCustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#presentcustomdialog18) | Supported | Supported | Supported |
| [updateCustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#updatecustomdialog12) | Supported | Not supported | Not supported |
| [CustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-custom-dialog) | Supported | Not supported (use **openAnimation** and **closeAnimation**) | Not supported |
| [showDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#showdialog) | Not supported | Not supported | Not supported |
| [showAlertDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showalertdialog) | Not supported | Supported | Not supported |
| [showActionSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showactionsheet) | Not supported | Supported | Not supported |
| [showActionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#showactionmenu11) | Not supported | Not supported | Not supported |
| [showDatePickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showdatepickerdialog) | Not supported | Not supported | Not supported |
| [CalendarPickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-calendarpicker-dialog) | Not supported | Not supported | Not supported |
| [showTimePickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showtimepickerdialog) | Not supported | Not supported | Not supported |
| [showTextPickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showtextpickerdialog) | Not supported | Not supported | Not supported |

- **maskColor**: customizes the color of the dialog mask.
- **openAnimation**: customizes the dialog entry animation, which also affects the mask animation. This API only supports simple animation settings and does not support complex animation customization.
- **closeAnimation**: customizes the dialog exit animation, which also affects the mask animation. This API only supports simple animation settings and does not support complex animation customization.
- **transition**: customizes the dialog entry and exit animation, which also affect the mask animation.
- **maskTransition** (supported since API version 19): customizes the dialog mask animation.

#### Dialog Mask Visibility Control

The **autoCancel** and **isModal** attributes control the visibility of the dialog mask.

Set **autoCancel** to **false** to disable the default behavior of dismissing the dialog when the mask is touched.

```
autoCancelOpt: promptAction.CustomDialogOptions = {
  builder: () => {
    this.myBuilder();
  },
  autoCancel: false,
} as promptAction.CustomDialogOptions;
// ...
build() {
  NavDestination() {
    Column() {
      Button('openCustomDialog autoCancel:false')
        .width('100%')
        .margin({ top: 10 })
        .onClick(() => {
          this.getUIContext().getPromptAction().openCustomDialog(this.autoCancelOpt);
        })

      // ...
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/cfkTQrhhT_Ow8nU6ClV7fw/en-us_image_0000002800109248.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=951405F8178A652D28E1960EC6C49B22C52592A51A681D13A25DA7A4FF932FB9)

Set **isModal** to **false** to change the default modal dialog to a non-modal dialog.

```
modalOpt: promptAction.CustomDialogOptions = {
  builder: () => {
    this.myBuilder();
  },
  isModal: false,
} as promptAction.CustomDialogOptions;
// ...
build() {
  NavDestination() {
    Column() {
      // ...
      Button('openCustomDialog isModal:false')
        .width('100%')
        .margin({ top: 10 })
        .onClick(() => {
          this.getUIContext().getPromptAction().openCustomDialog(this.modalOpt);
        })

      // ...
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/bK2BhRdnS220d9D-DIxg_g/en-us_image_0000002828549145.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F099B022E173102299C74AA7B510B6DA090CD304C9E70204DEF962955D2B26D)

#### Dialog Mask Style Control

This example demonstrates the dialog mask style control capabilities using **maskRect**, **immersiveMode**, and **maskColor**.

Set **maskRect** and **maskColor** to set the mask area and mask color.

```
maskOpt: promptAction.CustomDialogOptions = {
  builder: () => {
    this.myBuilder();
  },
  maskRect: {
    x: 0,
    y: 10,
    width: '100%',
    height: '90%'
  },
  maskColor: '#33AA0000'
} as promptAction.CustomDialogOptions;
// ...
build() {
  NavDestination() {
    Column() {
      // ...
      Button('openCustomDialog maskOpt')
        .width('100%')
        .margin({ top: 10 })
        .onClick(() => {
          this.getUIContext().getPromptAction().openCustomDialog(this.maskOpt);
        })

      // ...
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/s103UtAHTh-3iysJFDLG3g/en-us_image_0000002828669071.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FE274C3E5E1122D932A9F121F3BEBC2DA894A46FE965F327DEEEEB148483FED)

When **levelMode** is set to **LevelMode.EMBEDDED**, the following example shows how different **immersiveMode** values affect the mask's extension to the navigation bar and status bar.

```
  @State immersiveMode: ImmersiveMode = ImmersiveMode.DEFAULT;
  // ···
  build() {
    NavDestination() {
      Column() {
        // ···
        Button('openCustomDialog immersiveMode')
          .width('100%')
          .margin({ top: 10 })
          .onClick(() => {
            this.immersiveMode =
              this.immersiveMode == ImmersiveMode.DEFAULT ? ImmersiveMode.EXTEND : ImmersiveMode.DEFAULT;
            this.getUIContext().getPromptAction().openCustomDialog({
              builder: () => {
                this.myBuilder();
              },
              levelMode: LevelMode.EMBEDDED,
              immersiveMode: this.immersiveMode,
            })
          })

        // ···
      }
      .width('100%')
      .height('100%')
    }
  }
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/VZHDTLLpR82jiu-pJAjZ2A/en-us_image_0000002800269188.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0F4F0E98FEF825C3EFA294FBE49164BC0483794558D663CB8CAD91B99E219C6)

#### Dialog Mask Animation Control

This example demonstrates the dialog mask animation capabilities using **transition** and **maskTransition**.

Set **transition** to implement a unified animation for both the dialog and its mask.

```
  transitionOpt: promptAction.CustomDialogOptions = {
    builder: () => {
      this.myBuilder();
    },
    transition: TransitionEffect.OPACITY.animation({ duration: 3000 })
  } as promptAction.CustomDialogOptions;
  // ···
  build() {
    NavDestination() {
      Column() {
        // ···
        Button('openCustomDialog transition')
          .width('100%')
          .margin({ top: 10 })
          .onClick(() => {
            this.getUIContext().getPromptAction().openCustomDialog(this.transitionOpt);
          })

        // ···
      }
      .width('100%')
      .height('100%')
    }
  }
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/4NYcawcgQgKGXJgXwoL7hA/en-us_image_0000002800109250.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A46517373BEC6F99D6C17DB54E117D55A2884313067F77B3B2B9A5153A380E9)

Sets **maskTransition** to implement independent animation customization for the dialog mask.

```
Button('openCustomDialog maskTransition')
  .width('100%')
  .margin({ top: 10 })
  .onClick(() => {
    this.getUIContext().getPromptAction().openCustomDialog({
      builder: () => {
        this.myBuilder();
      },
      maskTransition: TransitionEffect.OPACITY.animation({ duration: 2000 })
        .combine(TransitionEffect.rotate({ z: 1, angle: 180 })),
    });
  })
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/zniD45Q7QTyttRmMPw8jTw/en-us_image_0000002828549147.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=D71456A7B52FEDB8F9E85312137DEA68F0D1F9713AE640C32CB93780EFD0D697)

Although [CustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-custom-dialog) does not support the **transition** API, the corresponding **openAnimation** and **closeAnimation** APIs can be used to customize the animation for opening and closing the dialog. Example code is as follows:

```
// xxx.ets

@CustomDialog
@Component
struct CustomDialogAnimationBuilder {
  controller?: CustomDialogController;

  build() {
    Column() {
      Text('title')
        .margin(10)
        .fontSize(20)
      Button('button1')
        .margin(10)
        .fontSize(20)
        .onClick(() => {
          this.controller?.close();
        })
      Button('button2')
        .margin(10)
        .fontSize(20)
        .onClick(() => {
          this.controller?.close();
        })
    }.width('100%')
    .height('50%')
  }
}

@Entry
@Component
export struct CustomDialogAnimation {
  animationController: CustomDialogController | null =
    new CustomDialogController({
      builder: CustomDialogAnimationBuilder(),
      closeAnimation: { duration: 2000 },
      openAnimation: { duration: 2000 }
    });

  aboutToDisappear(): void {
    this.animationController = null;
  }

  build() {
    NavDestination() {
      Column() {
        Button('CustomDialogController animate')
          .width('100%')
          .margin({ top: 10 })
          .onClick(() => {
            this.animationController?.open();
          })
      }
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/tPfkwNhjQdGtcuiF_JZjJg/en-us_image_0000002828669073.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC554CF72D39A25554456336CE9938C81BC6DFCFCC5F71CE663EA493239D0C1B)

#### Complete Sample Code

```
// xxx.ets
import { ImmersiveMode, LevelMode, promptAction } from '@kit.ArkUI';

@Entry
@Component
export struct CustomDialogControl {
  @State immersiveMode: ImmersiveMode = ImmersiveMode.DEFAULT;

  autoCancelOpt: promptAction.CustomDialogOptions = {
    builder: () => {
      this.myBuilder();
    },
    autoCancel: false,
  } as promptAction.CustomDialogOptions;

  modalOpt: promptAction.CustomDialogOptions = {
    builder: () => {
      this.myBuilder();
    },
    isModal: false,
  } as promptAction.CustomDialogOptions;

  maskOpt: promptAction.CustomDialogOptions = {
    builder: () => {
      this.myBuilder();
    },
    maskRect: {
      x: 0,
      y: 10,
      width: '100%',
      height: '90%'
    },
    maskColor: '#33AA0000'
  } as promptAction.CustomDialogOptions;

  transitionOpt: promptAction.CustomDialogOptions = {
    builder: () => {
      this.myBuilder();
    },
    transition: TransitionEffect.OPACITY.animation({ duration: 3000 })
  } as promptAction.CustomDialogOptions;

  @Builder
  myBuilder() {
    Column() {
      Text('title').margin(10).fontSize(20)
      Button('button1').margin(10).fontSize(20)
      Button('button2').margin(10).fontSize(20)
    }.width('100%').height('50%')
  }

  build() {
    NavDestination() {
      Column() {
        Button('openCustomDialog autoCancel:false')
          .width('100%')
          .margin({ top: 10 })
          .onClick(() => {
            this.getUIContext().getPromptAction().openCustomDialog(this.autoCancelOpt);
          })

        Button('openCustomDialog isModal:false')
          .width('100%')
          .margin({ top: 10 })
          .onClick(() => {
            this.getUIContext().getPromptAction().openCustomDialog(this.modalOpt);
          })

        Button('openCustomDialog maskOpt')
          .width('100%')
          .margin({ top: 10 })
          .onClick(() => {
            this.getUIContext().getPromptAction().openCustomDialog(this.maskOpt);
          })

        Button('openCustomDialog transition')
          .width('100%')
          .margin({ top: 10 })
          .onClick(() => {
            this.getUIContext().getPromptAction().openCustomDialog(this.transitionOpt);
          })

        Button('openCustomDialog immersiveMode')
          .width('100%')
          .margin({ top: 10 })
          .onClick(() => {
            this.immersiveMode =
              this.immersiveMode == ImmersiveMode.DEFAULT ? ImmersiveMode.EXTEND : ImmersiveMode.DEFAULT;
            this.getUIContext().getPromptAction().openCustomDialog({
              builder: () => {
                this.myBuilder();
              },
              levelMode: LevelMode.EMBEDDED,
              immersiveMode: this.immersiveMode,
            })
          })

        Button('openCustomDialog maskTransition')
          .width('100%')
          .margin({ top: 10 })
          .onClick(() => {
            this.getUIContext().getPromptAction().openCustomDialog({
              builder: () => {
                this.myBuilder();
              },
              maskTransition: TransitionEffect.OPACITY.animation({ duration: 2000 })
                .combine(TransitionEffect.rotate({ z: 1, angle: 180 })),
            });
          })
      }
      .width('100%')
      .height('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/Bb8nXeBjR12QMrMl6VPZog/en-us_image_0000002800269190.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4C90037D647034FE7B4373278BCD85DE8D38B59CEF85B0E341D677403BCEF0B)
