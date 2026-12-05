---
title: "Configuring a Scheduled Notification Pop-up"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-snackbar-scheduled-notification
fileName: ui-design-snackbar-scheduled-notification
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Immediate Operation"
updated: "2026-12-02 11:49:57"
---
# Configuring a Scheduled Notification Pop-up

#### Use Case

The function of configuring a scheduled notification pop-up is available since version 6.0.0(20).

[HdsSnackBar (instant actions)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdssnackbar) supports scheduled notifications. To do this, call the **show** method of the **HdsSnackBar** component to display the pop-up and set **duration** to a specified period (greater than 0 and default to 5000 milliseconds) after which the pop-up will disappear.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/5M_RVdVrT1GKgdziKmi9JA/en-us_image_0000002828549657.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA1BF0C5A4608EC93C3B9270D74F7C10EC95D01658F0CF7546FD96840158BD47)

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
2. Create the **UIContext**, create an **HdsSnackBar** object, namely, **hdsSnackBar**, and call the **show** method of the **HdsSnackBar** object to display the **HdsSnackBar** pop-up. The input parameters include **icon** (icon on the left), **message** (text displayed in the middle), **operation** (operation area on the right), and **style**. The operation area on the right contains a text button with a right arrow icon. In the **style** attribute, set **duration**, for example, **2000**, indicating that the **HdsSnackBar** pop-up will disappear after two seconds (2000 milliseconds).
3. You can set **arrowButtonId** and **nextFocusId** to customize the focus shift capability of the tabs.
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
      operationType: SnackBarOperationType.TEXT_WITH_ARROW,
      content: $r('sys.string.ohos_id_text_save_button_description_save_image'),
      arrowButtonId: 'snackBarArrowButton'
    }
    style: SnackBarStyleOptions = {
      nextFocusId: 'button',
      duration: 2000
    }
  
    build() {
      Column() {
        Blank()
          .height(400)
        Button('SnackBar pop-up with a text button and a right arrow icon, which disappears after 2s')
          .onClick(() => {
            this.hdsSnackBar.show(this.icon, this.message, this.operation, this.style);
          })
          .id("button")
  
        Button('Follow')
          .nextFocus({
            // The forward ID must be the same as the **arrowButtonId** passed in **SnackBarOperationOptions**.
            forward: 'snackBarArrowButton'
          })
      }
      .width('100%')
      .height('100%')
      .backgroundColor(0xF1F3F5)
    }
  }
  ```
