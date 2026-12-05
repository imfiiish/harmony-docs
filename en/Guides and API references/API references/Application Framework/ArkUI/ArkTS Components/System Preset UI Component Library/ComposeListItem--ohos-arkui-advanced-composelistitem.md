---
title: "ComposeListItem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-composelistitem
fileName: ohos-arkui-advanced-composelistitem
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > System Preset UI Component Library"
updated: "2026-12-02 11:57:19"
---
# ComposeListItem

The **ComposeListItem** component is a container that presents a series of items arranged in a column with the same width. You can use it to present data of the same type in a multiple and coherent row style, for example, images or text.

- This component is supported since API version 10. Updates will be marked with a superscript to indicate their earliest API version.
- This component can be used only in the stage model.
- If the **ComposeListItem** component has [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) and [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) configured, the compiler toolchain automatically generates an additional __Common__ node and mounts the universal attributes and universal events on this node rather than the **ComposeListItem** component itself. As a result, the configured universal attributes and universal events may fail to take effect or behave as intended. For this reason, avoid using universal attributes and events with the **ComposeListItem** component.

#### Modules to Import

```
import { ComposeListItem } from "@kit.ArkUI";
```

#### Child Components

Not supported

#### ComposeListItem

ComposeListItem({contentItem?: ContentItem, operateItem?: OperateItem})

Creates a **ComposeListItem** component that allows customization of the left, center, and right content areas.

**Decorator**: @Component

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| contentItem | [ContentItem](#contentitem) | No | @Prop | Elements on the left and in the center. **Atomic service API**: This API can be used in atomic services since API version 11. |
| operateItem | [OperateItem](#operateitem) | No | @Prop | Element on the right. **Atomic service API**: This API can be used in atomic services since API version 11. |

#### ContentItem

Defines elements for the left and center areas of the **ComposeListItem** component.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| iconStyle | [IconType](#icontype) | No | Yes | Icon style of the element on the left. If this parameter is not set or is set to **undefined**, the icon is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| icon | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Icon resource of the element on the left. If this parameter is not set or is set to **undefined**, the icon is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| symbolStyle18+ | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-symbolglyphmodifier#symbolglyphmodifier) | No | Yes | Symbol icon resource of the element on the left, which has higher priority than **icon**. If both **icon** and this parameter are set, only the symbol icon is displayed. If this parameter is not set or is set to **undefined**, the symbol icon is not displayed. **Atomic service API**: This API can be used in atomic services since API version 18. |
| primaryText | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Primary text of the element in the center. If this parameter is not set or is set to **undefined**, the primary text is not displayed. **Text processing rules**: Text will wrap to a new line when it exceeds the length limit. **Atomic service API**: This API can be used in atomic services since API version 11. |
| secondaryText | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Secondary text of the element in the center. If this parameter is not set or is set to **undefined**, the secondary text is not displayed. **Text processing rules**: Text will wrap to a new line when it exceeds the length limit. **Atomic service API**: This API can be used in atomic services since API version 11. |
| description | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Description of the element in the center. If this parameter is not set or is set to **undefined**, the description is not displayed. **Text processing rules**: Text will wrap to a new line when it exceeds the length limit. **Atomic service API**: This API can be used in atomic services since API version 11. |

#### IconType

Defines the icon type of the element on the left of the **ComposeListItem** component.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Value | Description |
| --- | --- | --- |
| BADGE | 1 | Badge with an icon size of 8 x 8 vp. |
| NORMAL_ICON | 2 | Small icon with an icon size of 16 x 16 vp. |
| SYSTEM_ICON | 3 | System icon with an icon size of 24 x 24 vp. |
| HEAD_SCULPTURE | 4 | Profile picture with an icon size of 40 x 40 vp. |
| APP_ICON | 5 | Application icon with an icon size of 64 x 64 vp. |
| PREVIEW | 6 | Preview image with an icon size of 96 x 96 vp. |
| LONGITUDINAL | 7 | Icon with a horizontal special ratio (width is greater than height), keeping the longest side at 96 vp. |
| VERTICAL | 8 | Icon with a vertical special ratio (height is greater than width), keeping the longest side at 96 vp. |

#### OperateItem

Defines the type of the element on the right of the **ComposeListItem** component.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| arrow | [OperateIcon](#operateicon) | No | Yes | Arrow with a size of 12 x 24 vp. If this parameter is not set or is set to **undefined**, the arrow is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| icon | [OperateIcon](#operateicon) | No | Yes | First icon with a size of 24 x 24 vp. If this parameter is not set or is set to **undefined**, the icon is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| subIcon | [OperateIcon](#operateicon) | No | Yes | Second icon with a size of 24 x 24 vp. If this parameter is not set or is set to **undefined**, the icon is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| button | [OperateButton](#operatebutton) | No | Yes | Button. If this parameter is not set or is set to **undefined**, the button is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| switch | [OperateCheck](#operatecheck) | No | Yes | Switch. If this parameter is not set or is set to **undefined**, the switch is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| checkbox | [OperateCheck](#operatecheck) | No | Yes | Check box with a size of 24 x 24 vp. If this parameter is not set or is set to **undefined**, the check box is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| radio | [OperateCheck](#operatecheck) | No | Yes | Radio button with a size of 24 x 24 vp. If this parameter is not set or is set to **undefined**, the radio button is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| image | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Image with a size of 48 x 48 vp. If this parameter is not set or is set to **undefined**, the image is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| symbolStyle18+ | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-symbolglyphmodifier#symbolglyphmodifier) | No | Yes | Symbol icon with a size of 48 x 48 vp. If this parameter is not set or is set to **undefined**, the symbol icon is not displayed. **Atomic service API**: This API can be used in atomic services since API version 18. |
| text | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Text. If this parameter is not set or is set to **undefined**, the text is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |

#### OperateIcon

Defines the type of the icon element on the right of the **ComposeListItem** component.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| value | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Resource of the icon or arrow on the right. **Atomic service API**: This API can be used in atomic services since API version 11. |
| symbolStyle18+ | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-symbolglyphmodifier#symbolglyphmodifier) | No | Yes | Resource of the symbol icon or arrow on the right, which has higher priority than **value**. If this parameter is not set or is set to **undefined**, the symbol icon is not displayed. **Atomic service API**: This API can be used in atomic services since API version 18. |
| action | ()=>void | No | Yes | Click event of the icon or arrow on the right. **Atomic service API**: This API can be used in atomic services since API version 11. |
| accessibilityText18+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility text, that is, accessible label name, of the icon or arrow on the right. If a component does not contain text information, it will not be announced by the screen reader when selected. In this case, the screen reader user cannot know which component is selected. To solve this problem, you can set accessibility text for components without text information. When such a component is selected, the screen reader announces the specified accessibility text, informing the user which component is selected. Default value: **""** **Atomic service API**: This API can be used in atomic services since API version 18. |
| accessibilityDescription18+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessible description of the icon or arrow on the right. You can provide comprehensive text explanations to help users understand the operation they are about to perform and its potential consequences, especially when these cannot be inferred from the component's attributes and accessibility text alone. If a component contains both text information and the accessible description, the text is announced first and then the accessible description, when the component is selected. Default value: **"Double-tap to activate"** **Atomic service API**: This API can be used in atomic services since API version 18. |
| accessibilityLevel18+ | string | No | Yes | Accessibility level of the icon or arrow on the right. It determines whether the component can be recognized by accessibility services. The options are as follows: **"auto"**: It is treated as "no" by the system. **"yes"**: The component can be recognized by accessibility services. **"no"**: The component cannot be recognized by accessibility services. **"no-hide-descendants"**: Neither the component nor its child components can be recognized by accessibility services. Default value: **"auto"** **Atomic service API**: This API can be used in atomic services since API version 18. |

#### OperateButton

Defines the type of the button element on the right of the **ComposeListItem** component.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| text | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Text of the button on the right. Default value: **""** **Atomic service API**: This API can be used in atomic services since API version 11. |
| accessibilityText18+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility text, that is, accessible label name, of the button on the right. If a component does not contain text information, it will not be announced by the screen reader when selected. In this case, the screen reader user cannot know which component is selected. To solve this problem, you can set accessibility text for components without text information. When such a component is selected, the screen reader announces the specified accessibility text, informing the user which component is selected. Default value: **""** **Atomic service API**: This API can be used in atomic services since API version 18. |
| accessibilityDescription18+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessible description of the button on the right. You can provide comprehensive text explanations to help users understand the operation they are about to perform and its potential consequences, especially when these cannot be inferred from the component's attributes and accessibility text alone. If a component contains both text information and the accessible description, the text is announced first and then the accessible description, when the component is selected. Default value: **"Double-tap to activate"** **Atomic service API**: This API can be used in atomic services since API version 18. |
| accessibilityLevel18+ | string | No | Yes | Accessibility level of the button on the right. It determines whether the component can be recognized by accessibility services. The options are as follows: **"auto"**: It is treated as "no" by the system. **"yes"**: The component can be recognized by accessibility services. **"no"**: The component cannot be recognized by accessibility services. **"no-hide-descendants"**: Neither the component nor its child components can be recognized by accessibility services. Default value: **"auto"** **Atomic service API**: This API can be used in atomic services since API version 18. |

#### OperateCheck

Defines the type where the element on the right of the **ComposeListItem** component is **Switch**, **CheckBox**, or **Radio**.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isCheck | boolean | No | Yes | Whether the switch, check box, or radio button on the right is selected. Default value: **false**. **true**: selected. **false**: not selected. **Atomic service API**: This API can be used in atomic services since API version 11. |
| onChange | (value: boolean)=>void | No | Yes | Callback invoked when the selected state of the switch, check box, or radio button on the right is changed. **true**: from not selected to selected. **false**: from selected to not selected. **Atomic service API**: This API can be used in atomic services since API version 11. |
| accessibilityText18+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility text, that is, accessible label name, of the switch, check box, or radio button on the right. If a component does not contain text information, it will not be announced by the screen reader when selected. In this case, the screen reader user cannot know which component is selected. To solve this problem, you can set accessibility text for components without text information. When such a component is selected, the screen reader announces the specified accessibility text, informing the user which component is selected. Default value: **""** **Atomic service API**: This API can be used in atomic services since API version 18. |
| accessibilityDescription18+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessible description of the switch, check box, or radio button on the right. You can provide comprehensive text explanations to help users understand the operation they are about to perform and its potential consequences, especially when these cannot be inferred from the component's attributes and accessibility text alone. If a component contains both text information and the accessible description, the text is announced first and then the accessible description, when the component is selected. By default, the announcement rules for the basic components **Switch**, **CheckBox**, and **Radio** are applied. **Atomic service API**: This API can be used in atomic services since API version 18. |
| accessibilityLevel18+ | string | No | Yes | Accessibility level of the switch, check box, or radio button on the right. It determines whether the component can be recognized by accessibility services. The options are as follows: **"auto"**: It is treated as "no" by the system. **"yes"**: The component can be recognized by accessibility services. **"no"**: The component cannot be recognized by accessibility services. **"no-hide-descendants"**: Neither the component nor its child components can be recognized by accessibility services. Default value: **"auto"** **Atomic service API**: This API can be used in atomic services since API version 18. |

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are not supported.

#### Example

#### Example 1: Configuring a Simple List Item

This example demonstrates how to create a simple list item that includes a primary text, a secondary text, a description, and a button with accompanying text on the right.

```
// This example demonstrates the basic functionality of the component, including the use of elements on the left and right.
import { IconType, ComposeListItem } from '@kit.ArkUI';

@Entry
@Component
struct ComposeListItemExample {
  build() {
    Column() {
      List() {
        ListItem() {
          ComposeListItem({
            contentItem: ({
              iconStyle: IconType.NORMAL_ICON,
              icon: $r('sys.media.ohos_app_icon'),
              primaryText: 'Double-line list',
              secondaryText: 'Secondary text',
              description: 'Description'
            }),
            operateItem: ({
              icon: {
                value: $r('sys.media.ohos_app_icon'),
                action: () => {
                  this.getUIContext().getPromptAction().showToast({
                    message: 'icon'
                  });
                } },
              text: 'Text on the right'
            })
          })
        }
      }
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/imFceccsSH-jAQulQFI3Jg/en-us_image_0000002800271492.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=214AA6C915ECEE0ABF7707724023607EAF29F1080606EBCFEFB10CFA44CA0B05)

#### Example 2: Implementing Screen Reader Announcement for Right-Side Elements

This example shows how to use the **accessibilityText**, **accessibilityDescription**, and **accessibilityLevel** properties to customize the screen reader announcements for different right-side elements such as icons, buttons, and radio buttons in a list item. This functionality is supported since API version 18.

```
import { IconType, ComposeListItem } from '@kit.ArkUI';
@Entry
@Component
struct ComposeListItemExample {
  build() {
    Column() {
      List() {
        ListItem() {
          ComposeListItem({
            contentItem: ({
              iconStyle: IconType.NORMAL_ICON,
              icon: $r('sys.media.ohos_app_icon'),
              primaryText: 'Double-line list',
              secondaryText: 'Secondary text',
              description: 'Description'
            }),
            operateItem: ({
              radio: {
                accessibilityText: 'Radio button', // Screen reader announcement for the radio button.
                accessibilityDescription: 'Unselected', // Description read by the screen reader when the radio button is unselected.
                accessibilityLevel: 'yes'  // Configure this element to be focused by accessibility screen readers.
              }
            })
          })
        }

        ListItem() {
          ComposeListItem({
            contentItem: ({
              iconStyle: IconType.NORMAL_ICON,
              icon: $r('sys.media.ohos_app_icon'),
              primaryText: 'Double-line list',
              secondaryText: 'Secondary text',
              description: 'Description'
            }),
            operateItem: ({
              button: {
                text: 'OK',
                accessibilityText: 'This is a button',
                accessibilityDescription: 'Double tap to activate',
                accessibilityLevel: 'no'  // Configure this button to be unrecognizable by screen reader services.
              }
            })
          })
        }

        ListItem() {
          ComposeListItem({
            contentItem: ({
              iconStyle: IconType.NORMAL_ICON,
              icon: $r('sys.media.ohos_app_icon'),
              primaryText: 'Double-line list',
              secondaryText: 'Secondary text',
              description: 'Description'
            }),
            operateItem: ({
              icon: {
                value: $r('sys.media.ohos_app_icon'),
                action: () => {
                  this.getUIContext().getPromptAction().showToast({
                    message: 'icon'
                  });
                },
                accessibilityText: 'This is an icon', // Screen reader announcement for the icon.
                accessibilityDescription: 'Double-tap to show the toast', // Description read by screen reader for the icon action.
                accessibilityLevel: 'yes'  // Configure this element to be focused by accessibility screen readers.
              }
            })
          })
        }
      }
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/ycq-iR24SyyIRAdMGhR4FQ/en-us_image_0000002800111560.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BDB1EB87CA09AD9521205BAD37FC640B3650E8887710D90A588FEDA46870860)

#### Example 3: Setting the Symbol Icon

This example demonstrates how to use **symbolStyle** in **ContentItem**, **OperateItem**, and **OperateIcon** to set custom symbol icons. This functionality is supported since API version 18.

```
import { IconType, ComposeListItem, SymbolGlyphModifier } from '@kit.ArkUI';
@Entry
@Component
struct ComposeListItemExample {
  build() {
    Column() {
      List() {
        ListItem() {
          ComposeListItem({
            contentItem: ({
              iconStyle: IconType.NORMAL_ICON,
              icon: $r('sys.symbol.house'),
              primaryText: 'Double-line list',
              secondaryText: 'Secondary text',
              description: 'Description'
            }),
            operateItem: ({
              image: $r('sys.symbol.car'),
            })
          })
        }

        ListItem() {
          ComposeListItem({
            contentItem: ({
              iconStyle: IconType.NORMAL_ICON,
              icon: $r('sys.symbol.house'),
              symbolStyle: new SymbolGlyphModifier($r('sys.symbol.bell')).fontColor([Color.Red]),
              primaryText: 'Double-line list',
              secondaryText: 'Secondary text',
              description: 'Description'
            }),
            operateItem: ({
              image: $r('sys.symbol.car'),
              symbolStyle: new SymbolGlyphModifier($r('sys.symbol.heart')).fontColor([Color.Pink]),
            })
          })
        }

        ListItem() {
          ComposeListItem({
            contentItem: ({
              iconStyle: IconType.NORMAL_ICON,
              icon: $r('sys.symbol.house'),
              symbolStyle: new SymbolGlyphModifier($r('sys.symbol.bell')).fontColor([Color.Blue]),
              primaryText: 'Double-line list',
              secondaryText: 'Secondary text',
              description: 'Description'
            }),
            operateItem: ({
              icon: {
                value: $r('sys.symbol.car'),
                symbolStyle: new SymbolGlyphModifier($r('sys.symbol.heart')).fontColor([Color.Orange]),
                action: () => {
                  this.getUIContext().getPromptAction().showToast({
                    message: 'icon'
                  });
                }
              }
            })
          })
        }
      }
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/Accw01VyRJ6LYbF3wmstNA/en-us_image_0000002828551449.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=68EB34F3CBA363CF614C53A6675F728350ED5B765BAA1A719F758F2C7EDA3D82)
