---
title: "Class (ContextMenuController)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-contextmenucontroller
fileName: arkts-apis-uicontext-contextmenucontroller
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > @ohos.arkui.UIContext (UIContext)"
updated: "2026-12-02 11:59:49"
---
# Class (ContextMenuController)

Provides the capability to control menu closing. You can use this API to proactively close a menu in specific scenarios, such as timed closing and closing by tapping outside the area.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 12.
- The APIs of this module can be used only in the stage model.
- In the following API examples, you must first use [getContextMenuController()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcontextmenucontroller12) in **UIContext** to obtain a **ContextMenuController** instance, and then call the APIs using the obtained instance.

#### close12+

close(): void

Closes the menu currently displayed through **bindContextMenu**. If no menu is displayed, calling this API has no effect.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Example**

This example demonstrates how to trigger the **close()** API of **ContextMenuController** via a timer to close the menu automatically after a specified delay.

```
import { ContextMenuController } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  menu: ContextMenuController = this.getUIContext().getContextMenuController();

  @Builder MenuBuilder() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Button('Test ContextMenu1 Close')
      Divider().strokeWidth(2).margin(5).color(Color.Black)
      Button('Test ContextMenu2')
      Divider().strokeWidth(2).margin(5).color(Color.Black)
      Button('Test ContextMenu3')
    }
    .width(200)
    .height(160)
  }

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Button('Start Timer').onClick(() => {
        // Call the close method to close the menu after a 10-second delay.
        setTimeout(() => {
          this.menu.close();
        }, 10000);
      })

      Column() {
        Text('Test ContextMenu close')
          .fontSize(20)
          .width('100%')
          .height(500)
          .backgroundColor(0xAFEEEE)
          .textAlign(TextAlign.Center)
      }
      // Bind the custom menu, triggered by a long press.
      .bindContextMenu(this.MenuBuilder, ResponseType.LongPress)
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/NlMzJEpNTqiPZkQudWXL5w/en-us_image_0000002828670657.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA7EB6F0D83D2CB451082F7F9DC4B19C93159611200BE59DAAE2BD371DF7B239)
