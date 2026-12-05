---
title: "Cursor Control"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-cursor
fileName: ts-universal-attributes-cursor
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Interaction Attributes"
updated: "2026-12-02 12:00:10"
---
# Cursor Control

You can control the display style of the mouse cursor.

This feature is supported since API version 11. Updates will be marked with a superscript to indicate their earliest API version.

#### cursorControl

#### setCursor

setCursor(value: PointerStyle): void

Sets the current mouse cursor style. This API can be used globally in method statements.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [PointerStyle](#pointerstyle) | All consistent | Cursor style. |

#### restoreDefault

restoreDefault(): void

Restores the mouse cursor to the default arrow style. This API can be used globally in method statements.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### PointerStyle

type PointerStyle = pointer.PointerStyle

Defines the pointer style.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| [pointer.PointerStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pointer#pointerstyle) | Pointer style. |

Directly using **cursorControl** can lead to the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). To avoid this, obtain the [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) object using the **getUIContext()** API and then obtain the **cursorControl** bound to the instance using the [getCursorController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcursorcontroller12) API.

#### Example

This example demonstrates how to change the mouse cursor style using **setCursor**.

```
// xxx.ets
import { pointer } from '@kit.InputKit';

@Entry
@Component
struct CursorControlExample {
  @State text: string = '';
  controller: TextInputController = new TextInputController()

  build() {
    Column() {
      Row()
        .height(200)
        .width(200)
        .backgroundColor(Color.Green)
        .position({ x: 60, y: 70 })
        .onHover((flag) => {
          if (flag) {
            // You are advised to use this.getUIContext().getCursorController().setCursor().
            cursorControl.setCursor(pointer.PointerStyle.EAST)
          } else {
            // You are advised to use this.getUIContext().getCursorController().restoreDefault().
            cursorControl.restoreDefault()
          }
        })
      Row()
        .height(200)
        .width(200)
        .backgroundColor(Color.Blue)
        .position({ x: 130, y: 120 })
        .onHover((flag) => {
          if (flag) {
            // You are advised to use this.getUIContext().getCursorController().setCursor().
            cursorControl.setCursor(pointer.PointerStyle.WEST)
          } else {
            // You are advised to use this.getUIContext().getCursorController().restoreDefault().
            cursorControl.restoreDefault()
          }
        })
    }.width('100%')
  }
}
```

Diagrams:

When the mouse hovers over the blue area, it displays a west-pointing arrow cursor style.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/-Po3e-MvQAuq4b7VWaxdjg/en-us_image_0000002800110996.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=779EA454B49D8A6AE7BA013F73CA5255CEC813B04B29C7A806A0613F0E61BD61)

When the mouse hovers over the green area, it displays an east-pointing arrow cursor style.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/4Joo3Qu7Q22a_r6Sbi0MVA/en-us_image_0000002828550887.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=927B92750E7AF32C05658B51C046F50F7051C60BB932A42ABB49C01B994006FE)
