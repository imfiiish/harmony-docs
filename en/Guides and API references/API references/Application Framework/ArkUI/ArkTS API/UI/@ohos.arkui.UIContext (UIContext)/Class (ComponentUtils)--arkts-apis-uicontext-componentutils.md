---
title: "Class (ComponentUtils)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentutils
fileName: arkts-apis-uicontext-componentutils
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > @ohos.arkui.UIContext (UIContext)"
updated: "2026-12-02 11:59:33"
---
# Class (ComponentUtils)

Provides the capability of obtaining the coordinates, size, translation, scale, rotation, and affine matrix of the drawing area of a component. It applies to scenarios where the drawing area information of a component needs to be queried, helping you obtain the layout result of the component.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 10.
- The APIs of this module can be used only in the stage model.
- In the following API examples, you must first use [getComponentUtils()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentutils) in **UIContext** to obtain a **ComponentUtils** instance, and then call the APIs using the obtained instance.

#### getRectangleById

getRectangleById(id: string): componentUtils.ComponentInfo

Obtains the size, position, translation, scaling, rotation, and affine matrix information of the specified component.

This API must be used after the layout of the target component is complete to obtain the area size information of the target component. It is recommended that you use this API in the [layout callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-inspector). If a component is dynamically created but not mounted to the component tree, the component information after measurement and layout cannot be obtained through this API. This is because the component has generally not undergone measurement and layout by the UI framework. Ensure that the component is mounted to the component tree before attempting to obtain the component information.

The component position returned by this API is the layout position. Some attributes are not supported for calculation, such as the position setting attributes [offset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#offset), [markAnchor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#markanchor), and [position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#position) of the [Edges](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edges12) and [LocalizedEdges](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizededges12) types, as well as the graphics transformation attributes [rotate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#rotate), [translate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#translate), [scale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#scale), and [transform](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#transform). You can use the alternative API [getPositionToWindowWithTransform](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#getpositiontowindowwithtransform12) to obtain the position offset of the component relative to the window with drawing attributes.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | string | Yes | Unique ID of the component. Ensure that the component corresponding to this ID has been mounted to the component tree and its layout is complete. |

**Return value**

| Type | Description |
| --- | --- |
| [componentUtils.ComponentInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentutils#componentinfo) | Size, position, translation, scale, rotation, and affine matrix information of the component. |

**Error codes**

For details about the error codes, see [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

| ID | Error Message |
| --- | --- |
| 100001 | UI execution context not found. |

**Example**

```
import { ComponentUtils } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  @State message: string = 'Hello World';

  build() {
    RelativeContainer() {
      Text(this.message)
        .id('HelloWorld')
        .fontSize($r('app.float.page_text_font_size'))
        .fontWeight(FontWeight.Bold)
        .alignRules({
          center: { anchor: '__container__', align: VerticalAlign.Center },
          middle: { anchor: '__container__', align: HorizontalAlign.Center }
        })
        .onClick(() => {
          this.message = 'Welcome';
          let componentUtils: ComponentUtils = this.getUIContext().getComponentUtils();
          let componentInfo = componentUtils.getRectangleById("HelloWorld");
          let width = componentInfo.size.width; // Obtain the component width.
          let height = componentInfo.size.height; // Obtain the component height.
          let localOffsetX = componentInfo.localOffset.x; // Obtain the x-axis offset of the component relative to its parent component.
          let localOffsetY = componentInfo.localOffset.y; // Obtain the y-axis offset of the component relative to its parent component.
          console.info(`width: ${width}, height: ${height}, localOffsetX: ${localOffsetX}, localOffsetY: ${localOffsetY}`);
        })
    }
    .height('100%')
    .width('100%')
  }
}
```
