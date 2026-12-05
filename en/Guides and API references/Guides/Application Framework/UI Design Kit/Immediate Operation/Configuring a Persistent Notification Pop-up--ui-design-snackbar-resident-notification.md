---
title: "Configuring a Persistent Notification Pop-up"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-snackbar-resident-notification
fileName: ui-design-snackbar-resident-notification
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Immediate Operation"
updated: "2026-12-02 11:49:51"
---
# Configuring a Persistent Notification Pop-up

#### Use Case

The function of configuring a persistent notification pop-up is available since version 6.0.0(20).

[HdsSnackBar (instant actions)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdssnackbar) supports persistent notifications. To do this, call the **show** method of the **HdsSnackBar** component to display the pop-up and set **duration** to **-1** to make the pop-up displayed in persistent mode.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/RmOatjqaQpKIHvbeNv5yUw/en-us_image_0000002800109764.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0178E97C2D3183DA1973B3EF13534C1FCEE7E1E640F8C45CCF831BA01C60F94)

#### Development Procedure

1. Import required modules.
  ```
  import {
    HdsSnackBar,
    SnackBarIconOptions,
    SnackBarMessageOptions,
    SnackBarOperationOptions,
    SnackBarStyleOptions,
    SnackBarOperationType
  } from '@kit.UIDesignKit';
  ```
2. Create the **UIContext**, create an **HdsSnackBar** object, namely, **hdsSnackBar**, and call the **show** method of the **HdsSnackBar** object to display the **HdsSnackBar** pop-up. The input parameters include **icon** (icon on the left), **message** (text displayed in the middle), **operation** (operation area on the right), and **style**. The operation area on the right contains a text button with a close icon. For the **style** attribute, set **duration** to **-1**, indicating a persistent **HdsSnackBar** pop-up.
3. You can set **textButtonId** and **nextFocusId** to customize the focus shift capability of the tabs.
  ```
  @Entry
  @ComponentV2
  struct Index {
    uiContext: UIContext = this.getUIContext();
    hdsSnackBar: HdsSnackBar = new HdsSnackBar(this.uiContext);
    icon: SnackBarIconOptions = {
      icon: $r('sys.symbol.checkmark_circle')
    }
    message: SnackBarMessageOptions = {
      title: $r('sys.string.ohos_id_text_location_button_description_current_position'),
      content: $r('sys.string.ohos_id_text_save_button_description_save')
    }
    operation: SnackBarOperationOptions = {
      operationType: SnackBarOperationType.TEXT_WITH_CLOSE,
      content: $r('sys.string.ohos_id_text_save_button_description_save_image'),
      textButtonId: 'snackBarTextButton'
    }
    style: SnackBarStyleOptions = {
      nextFocusId: 'button',
      duration: -1
    }
  
    build() {
      Column() {
        Blank()
          .height(400)
        Button('SnackBar pop-up with a text button and a close icon in the right operation area, persistent')
          .onClick(() => {
            this.hdsSnackBar.show(this.icon, this.message, this.operation, this.style);
          })
          .id("button")
  
        Button('Follow')
          .nextFocus({
            // The forward ID must be the same as the **textButtonId** passed in **SnackBarOperationOptions**.
            forward: 'snackBarTextButton'
          })
      }
      .width('100%')
      .height('100%')
      .backgroundColor(0xF1F3F5)
    }
  }
  ```
