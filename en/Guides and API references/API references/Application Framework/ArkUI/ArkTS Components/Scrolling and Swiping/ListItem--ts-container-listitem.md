---
title: "ListItem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem
fileName: ts-container-listitem
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Scrolling and Swiping"
updated: "2026-12-02 11:56:24"
---
# ListItem

**ListItem** is used to display a specific list item in a list. It supports capabilities such as swipe-out menus, selected states, mouse frame selection, and card styles. It must be used with the **List** component. It is applicable to scenarios where content needs to be displayed in a list and interactive operations (such as swipe-to-delete and selection marking) need to be performed on individual list items.

- This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.
- The parent of this component can only be List or ListItemGroup.
- When this component is used with LazyForEach, its child components are created when it is created. When this component is used with if/else or ForEach, or when the parent component is List or ListItemGroup, its child components are created when it is laid out.

#### Child Components

This component can contain a single child component.

#### APIs

#### ListItem10+

ListItem(value?: ListItemOptions)

Creates a **ListItem** component.

**Widget capability**: This API can be used in ArkTS widgets since API version 10.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ListItemOptions](#listitemoptions10) | No | Used to provide optional parameters for the **ListItem**. This object contains the **style** parameter of the [ListItemStyle](#listitemstyle10) enum type. Pass this parameter when the card style (**ListItemStyle.CARD**) needs to be set. If it is not passed, the default configuration (no style) is used. Default value: **{ style: ListItemStyle.NONE }** |

#### ListItem(deprecated)

ListItem(value?: string)

Creates a **ListItem** component.

This API is supported since API version 7 and deprecated since API version 10. You are advised to use [ListItem10+](#listitem10) instead.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | string | No | This parameter is deprecated and does not take effect in the current version. You are advised to use [ListItem10+](#listitem10) instead. |

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes), the following attributes are supported.

#### sticky(deprecated)

sticky(value: Sticky)

Sets the sticky effect of the list item.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [sticky](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#sticky9) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Sticky](#stickydeprecated) | Yes | Sticky effect of the list item. Default value: **Sticky.None** |

#### editable(deprecated)

editable(value: boolean | EditMode)

Sets whether to enable edit mode, where the list item can be deleted or moved.

This API is supported since API version 7 and deprecated since API version 9. No substitute is provided.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean \| [EditMode](#editmodedeprecated) | Yes | Whether the **ListItem** element is editable. Set to **true** to enter edit mode, in which you can delete or move list items; set to **false** to make it non-editable. When set to an **EditMode** enum value, **None** indicates that edit operations are not restricted, **Deletable** indicates deletable, and **Movable** indicates movable. Default value: **false** |

#### selectable8+

selectable(value: boolean)

Sets whether the current **ListItem** element can be selected by mouse frame selection. This takes effect only when the parent [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component has [multiSelectable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#multiselectable8) set to **true** to enable mouse frame selection.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether the **ListItem** element can be selected by mouse frame selection. When set to **true**, it can be selected by mouse frame selection; when set to **false**, it cannot. Default value: **true** **Note:** This takes effect only when the outer [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component sets [multiSelectable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#multiselectable8) to **true** to enable mouse frame selection. |

#### selected10+

selected(value: boolean)

Sets whether the list item is selected. This attribute supports two-way binding through [$](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-two-way-sync). This attribute must be used before the [polymorphic style](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-polymorphic-style) is set. Otherwise, the selected style settings will not take effect.

**Widget capability**: This API can be used in ArkTS widgets since API version 10.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether the **ListItem** is selected. The value **true** means the selected state, and **false** means the default state. Default value: **false** **Note:** This attribute must be set before the polymorphic style is set for the selected state style to take effect. |

#### swipeAction9+

swipeAction(value: SwipeActionOptions)

Sets the swipe action item displayed when the list item is swiped out from the screen edge.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [SwipeActionOptions](#swipeactionoptions9) | Yes | Configuration of the swipe-out component of the **ListItem**, used to set the component displayed when swiped out, the swipe effect, and the swipe state callback. |

#### Sticky(deprecated)

Enumerates the sticky effects for list items.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [StickyStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#stickystyle9) of the List component instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| None | 0 | No sticky effect. |
| Normal | 1 | The current item sticks to the top. |
| Opacity | 2 | The current item sticks to the top with an opacity change effect. |

#### EditMode(deprecated)

Enumerates the edit modes of list items.

This API is supported since API version 7 and deprecated since API version 9. No substitute is provided.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| None | 0 | No restriction on the edit operation. |
| Deletable | 1 | Deletable. |
| Movable | 2 | Movable. |

#### SwipeEdgeEffect9+

Enumerates the edge effects.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Spring | 0 | The **ListItem** can continue to be swiped after the swipe distance exceeds the size of the swipe-out component. If a delete area is set, the **ListItem** can continue to be swiped after the swipe distance exceeds the delete threshold, and it rebounds along the spring damping curve after being released. |
| None | 1 | The swipe distance of the **ListItem** cannot exceed the size of the swipe-out component. If a delete area is set, the swipe distance of the **ListItem** cannot exceed the delete threshold, and when a delete callback is set, releasing the **ListItem** after the delete threshold is reached triggers the delete callback. |

#### SwipeActionOptions9+

In the **@builder** functions corresponding to **start** and **end**, the top-level component must be a single component. If the top level is a rendering control statement such as **if**/**else** or **ForEach**, ensure that it can generate only a single component. Otherwise, undefined behavior may occur.

The swipe gesture works only in the list item area. If a child component is swiped out of the list item area, the portion outside the list item does not respond to the swipe gesture. Therefore, in multi-column mode, you are advised not to set the swipe-out component too wide.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| start | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) \| [SwipeActionItem](#swipeactionitem10) | No | Yes | Component on the left side of the list item when the list item is swiped rightward (in vertical layout of the List) or above the list item when the list item is swiped downward (in horizontal layout of the List). Default value: none (when not set, the swipe-out component on this side is not displayed) **Note:** When the value is **CustomBuilder** or the builder of **SwipeActionItem**, the top level of the **@builder** function must be a single component; otherwise, undefined behavior may occur. **Atomic service API:** This API is supported in atomic services since API version 11. |
| end | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) \| [SwipeActionItem](#swipeactionitem10) | No | Yes | Component on the right side of the list item when the list item is swiped leftward (in vertical layout of the List) or below the list item when the list item is swiped upward (in horizontal layout of the List). Default value: none (when not set, the swipe-out component on this side is not displayed) **Note:** When the value is **CustomBuilder** or the builder of **SwipeActionItem**, the top level of the **@builder** function must be a single component; otherwise, undefined behavior may occur. **Atomic service API:** This API is supported in atomic services since API version 11. |
| edgeEffect | [SwipeEdgeEffect](#swipeedgeeffect9) | No | Yes | Swipe effect. Default value: **SwipeEdgeEffect.Spring** **SwipeEdgeEffect.Spring** indicates the spring effect. When the swipe distance exceeds the size of the swipe-out component, the list item can continue to be swiped and then bounces back along the spring damping curve. **SwipeEdgeEffect.None** indicates no spring effect, and the swipe distance cannot exceed the size of the swipe-out component. **Atomic service API:** This API can be used in atomic services since API version 11. |
| onOffsetChange11+ | (offset: number) => void | No | Yes | Triggered when the position changes as the list item is swiped left or right (when the list direction is vertical) or swiped up or down (when the list direction is horizontal). The unit is vp. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |

#### SwipeActionItem10+

Configures the **start** or **end** swipe-out item in [SwipeActionOptions](#swipeactionoptions9), including the action item displayed when swiping out, the distance threshold of the long-distance action area, and the callbacks for entering and exiting the long-distance action area, triggering the action when the finger is lifted, and state changes.

When used as a **start** swipe-out item, it is displayed on the left of the **ListItem** when the **List** is in vertical layout, and above the **ListItem** when the **List** is in horizontal layout. When used as an end swipe-out item, it is displayed on the right of the **ListItem** when the **List** is in vertical layout, and below the **ListItem** when the **List** is in horizontal layout.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| actionAreaDistance | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Distance threshold for triggering deletion after a long swipe. That is, after the swipe-out component is completely swiped into the viewport (the visible area), the distance threshold for continuing to swipe to trigger deletion. Default value: **56vp** **Note:** Percentage values are not supported. If the deletion distance threshold is greater than or equal to the size of the **ListItem** in the swipe direction minus the size of the swipe-out component in the swipe direction, or if the deletion distance threshold is less than or equal to 0, no delete area is formed. **Atomic service API:** This API can be used in atomic services since API version 11. |
| onAction | () => void | No | Yes | Triggered when the finger is lifted after the component enters the long-swipe delete area. **Note:** When the final value of **actionAreaDistance** is greater than 0 and less than the size of the **ListItem** in the swipe direction minus the size of the swipe-out component in the swipe direction, the callback is triggered only when the position where the finger is released after swiping is greater than or equal to this value. If **actionAreaDistance** is not set, the default value **56vp** is used for calculation. **Atomic service API:** This API can be used in atomic services since API version 11. |
| onEnterActionArea | () => void | No | Yes | Callback triggered when the swiped list item enters the delete area. It is triggered only once each time the item enters the area. **Note:** When the final value of **actionAreaDistance** is greater than 0 and less than the size of the **ListItem** in the swipe direction minus the size of the swipe-out component in the swipe direction, the callback is triggered only when the item enters this area. If **actionAreaDistance** is not set, the default value **56vp** is used for calculation. **Atomic service API:** This API can be used in atomic services since API version 11. |
| onExitActionArea | () => void | No | Yes | Callback triggered when the swiped list item exits the delete area. It is triggered only once each time the item exits the area. **Note:** When the final value of **actionAreaDistance** is greater than 0 and less than the size of the **ListItem** in the swipe direction minus the size of the swipe-out component in the swipe direction, the callback is triggered only when the item exits this area. If actionAreaDistance is not set, the default value **56vp** is used for calculation. **Atomic service API:** This API can be used in atomic services since API version 11. |
| builder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Yes | Operation item displayed when the list item is swiped left or right (when the list direction is vertical) or swiped up or down (when the list direction is horizontal). Default value: none (no operation item is displayed when this parameter is not set) **NOTE** When **builderComponent** is also set, **builderComponent** takes precedence over this parameter. That is, when both **builder** and **builderComponent** are set, the value set by **builderComponent** prevails. **Atomic service API:** This API can be used in atomic services since API version 11. |
| builderComponent18+ | [ComponentContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentcontent) | No | Yes | Operation item displayed when the list item is swiped left or right (when the list direction is vertical) or swiped up or down (when the list direction is horizontal). Default value: none (no operation item is displayed when this parameter is not set) **NOTE** This parameter takes precedence over the **builder** parameter. That is, when both **builder** and **builderComponent** are set, the value set by **builderComponent** prevails. It is not recommended to use the same **builderComponent** for different **start**/**end** items at the same time; otherwise, display issues may occur. **Atomic service API:** This API can be used in atomic services since API version 18. |
| onStateChange11+ | (state:[SwipeActionState](#swipeactionstate11)) => void | No | Yes | Callback triggered when the swipe state of the list item changes. **Atomic service API:** This API can be used in atomic services since API version 12. |

#### ListItemOptions10+

Defines **ListItem** component configuration options.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| style | [ListItemStyle](#listitemstyle10) | No | Yes | Card style of the **ListItem** component. Default value: **ListItemStyle.NONE** When set to **ListItemStyle.NONE**, no style is applied. When set to **ListItemStyle.CARD**, it is recommended to use it together with **ListItemGroupStyle.CARD** of [ListItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitemgroup) to display the default card style. In card style, the default specifications of ListItem are as follows: height 48 vp, width 100%, and left and right padding 8 vp. To implement adaptive height of ListItem, set **height** to **undefined**. In card style, default styles are provided for the focused, hovered, pressed, selected, and disabled states of the list items in the card. **Note:** When set to **ListItemStyle.CARD**, the **listDirection** attribute of List must be **Axis.Vertical**. If it is set to **Axis.Horizontal**, the display will be disordered. The **alignListItem** attribute of List defaults to **ListItemAlign.Center**, and the list items are displayed centered. |

#### ListItemStyle10+

Enumerates the card styles of the **ListItem** component.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| NONE | 0 | No style. |
| CARD | 1 | Default card style. |

#### SwipeActionState11+

Enumerates swipe states of list items.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| COLLAPSED | 0 | Collapsed state, in which the action items are hidden. |
| EXPANDED | 1 | Expanded state, in which the action items are displayed. **NOTE** The swipe action items must be set for the list item. |
| ACTIONING | 2 | Long-distance state, in which the list item is deleted after it enters the long-distance deletion area. **NOTE** This state can be entered only when the final value of **actionAreaDistance** is greater than 0 and less than the size of the list item in the swipe direction minus the size of the swipe-out component in the swipe direction, and the position where the finger is released after swiping is greater than or equal to this value. |

#### Events

#### onSelect8+

onSelect(event: (isSelected: boolean) => void)

Triggered when the selected state of the list item for multiselect changes.

This callback is triggered when the outer [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component has [multiSelectable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#multiselectable8) set to **true** to enable mouse box selection, and the [selectable](#selectable8) attribute of the current ListItem is set to **true**.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isSelected | boolean | Yes | Whether the list item is selected for multi-select. Returns **true** if the list item is selected for multi-select; returns **false** otherwise. |

#### ListItemSwipeActionManager21+

Implements the swipe action menu manager for list items.

**Atomic service API**: This API can be used in atomic services since API version 21.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### expand21+

expand(node: FrameNode, direction: ListItemSwipeActionDirection): void

Expands the swipe action menu for the specified list item.

- If the show parameter of the cachedCount attribute of the List component is set to true, ListItems that have been preloaded outside the display area of the List support expansion. Otherwise, nodes outside the display area of the List do not support expansion.

**Atomic service API**: This API can be used in atomic services since API version 21.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| node | [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) | Yes | **ListItem** node object. |
| direction | [ListItemSwipeActionDirection](#listitemswipeactiondirection21) | Yes | Swipe action menu display direction for the **ListItem** component. |

**Error codes**

For details about the error codes, see [Custom Node Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node).

| ID | Error Message |
| --- | --- |
| 100023 | The component type of the node is incorrect. |
| 106203 | The node not mounted to component tree. |

#### collapse21+

collapse(node: FrameNode): void

Collapses the swipe action menu for the specified list item.

**Atomic service API**: This API can be used in atomic services since API version 21.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| node | [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) | Yes | **ListItem** node object. |

**Error codes**

For details about the error codes, see [Custom Node Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node).

| ID | Error Message |
| --- | --- |
| 100023 | The component type of the node is incorrect. |
| 106203 | The node not mounted to component tree. |

#### ListItemSwipeActionDirection21+

Enumerates the swipe action menu display directions for **ListItem** components.

**Atomic service API**: This API can be used in atomic services since API version 21.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| START | 0 | When the list direction is vertical, this value indicates the left side of the **ListItem** in LTR (Left-To-Right) mode and the right side of the **ListItem** in RTL (Right-To-Left) mode. When the list direction is horizontal, this value indicates the top side of the **ListItem**. |
| END | 1 | For vertical lists: right side in LTR mode, left side in RTL mode. For horizontal lists: bottom side. |

#### Example

#### Example 1: Creating a List Item

This example demonstrates the basic usage of creating a list item.

```
// xxx.ets
export class ListDataSource implements IDataSource {
  private list: number[] = [];

  constructor(list: number[]) {
    this.list = list;
  }

  totalCount(): number {
    return this.list.length;
  }

  getData(index: number): number {
    return this.list[index];
  }

  registerDataChangeListener(listener: DataChangeListener): void {
  }

  unregisterDataChangeListener(listener: DataChangeListener): void {
  }
}

@Entry
@Component
struct ListItemExample {
  private arr: ListDataSource = new ListDataSource([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]);

  build() {
    Column() {
      List({ space: 20, initialIndex: 0 }) {
        LazyForEach(this.arr, (item: number) => {
          ListItem() {
            Text('' + item)
              .width('100%')
              .height(100)
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .borderRadius(10)
              .backgroundColor(0xFFFFFF)
          }
        }, (item: number) => item.toString())
      }.width('90%')
      .scrollBar(BarState.Off)
    }.width('100%').height('100%').backgroundColor(0xDCDCDC).padding({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/rthhv_s9T_iM7XEEznehNg/en-us_image_0000002828550959.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB342FA84E0FA99C350B727717657D29D1151A124C874BD67FB7156709BD8964)

#### Example 2: Setting the Swipe Action Item

This example shows how to set the swipe action item for a list item using **swipeAction**.

```
// xxx.ets
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct ListItemExample2 {
  @State arr: number[] = [0, 1, 2, 3, 4];
  @State enterEndDeleteAreaString: string = 'not enterEndDeleteArea';
  @State exitEndDeleteAreaString: string = 'not exitEndDeleteArea';
  private scroller: ListScroller = new ListScroller();

  @Builder
  itemEnd() {
    Row() {
      Button('Delete').margin(4)
      Button('Set').margin(4).onClick(() => {
        try {
          this.scroller.closeAllSwipeActions();
        } catch (error) {
          console.error(`Failed to close all swipe actions. Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
        }
      })
    }.padding(4).justifyContent(FlexAlign.SpaceEvenly)
  }

  build() {
    Column() {
      List({ space: 10, scroller: this.scroller }) {
        ForEach(this.arr, (item: number) => {
          ListItem() {
            Text('item' + item)
              .width('100%')
              .height(100)
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .borderRadius(10)
              .backgroundColor(0xFFFFFF)
          }
          .transition(TransitionEffect.OPACITY)
          .swipeAction({
            end: {
              builder: () => {
                this.itemEnd()
              },
              onAction: () => {
                this.getUIContext()?.animateTo({ duration: 1000 }, () => {
                  let index = this.arr.indexOf(item);
                  this.arr.splice(index, 1);
                });
              },
              actionAreaDistance: 56,
              onEnterActionArea: () => {
                this.enterEndDeleteAreaString = 'enterEndDeleteArea';
                this.exitEndDeleteAreaString = 'not exitEndDeleteArea';
              },
              onExitActionArea: () => {
                this.enterEndDeleteAreaString = 'not enterEndDeleteArea';
                this.exitEndDeleteAreaString = 'exitEndDeleteArea';
              }
            }
          })
        }, (item: number) => item.toString())
      }

      Text(this.enterEndDeleteAreaString).fontSize(20)
      Text(this.exitEndDeleteAreaString).fontSize(20)
    }
    .padding(10)
    .backgroundColor(0xDCDCDC)
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/1ED5xFGgS6SctxLm02Tv0g/en-us_image_0000002828670891.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=487CAFC080A68C869117C526179D3C3FE166E45D9BB21232CEF3914F83B374F1)

#### Example 3: Applying a Card-style Effect

This example illustrates the card-style effect of the **ListItem** component.

```
// xxx.ets
@Entry
@Component
struct ListItemExample3 {
  build() {
    Column() {
      List({ space: 4, initialIndex: 0 }) {
        ListItemGroup({ style: ListItemGroupStyle.CARD }) {
          ForEach([ListItemStyle.CARD, ListItemStyle.CARD, ListItemStyle.NONE], (itemStyle: ListItemStyle, index?: number) => {
            ListItem({ style: itemStyle }) {
              Text('' + index)
                .width('100%')
                .textAlign(TextAlign.Center)
            }
          })
        }

        ForEach([ListItemStyle.CARD, ListItemStyle.CARD, ListItemStyle.NONE], (itemStyle: ListItemStyle, index?: number) => {
          ListItem({ style: itemStyle }) {
            Text('' + index)
              .width('100%')
              .textAlign(TextAlign.Center)
          }
        })
      }
      .width('100%')
      .multiSelectable(true)
      .backgroundColor(0xDCDCDC)
    }
    .width('100%')
    .padding({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/2zc6bHEITQagwe1Lf_Ykfg/en-us_image_0000002800271008.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB0494779AAE92A1FB0B985CC854D33C8AB36AAAABBB7260B1CBF4C22ABBBDD2)

#### Example 4: Setting the Swipe Action Item Using ComponentContent

This example demonstrates how to set the action items displayed during swipe operations in **ListItem** using [ComponentContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentcontent#componentcontent-1).

```
// xxx.ets
import { ComponentContent } from '@kit.ArkUI';
import { BusinessError } from '@kit.BasicServicesKit';

class BuilderParams {
  text: string | Resource;
  scroller: ListScroller;

  constructor(text: string | Resource, scroller: ListScroller) {
    this.text = text;
    this.scroller = scroller;
  }
}

@Builder
function itemBuilder(params: BuilderParams) {
  Row() {
    Button(params.text).margin(4)
    Button('Set').margin(4).onClick(() => {
      try {
        params.scroller.closeAllSwipeActions();
      } catch (err) {
        let error: BusinessError = err as BusinessError;
        console.error(`closeAllSwipeActions failed, error code: ${error.code}, message: ${error.message}`);
      }
    })
  }.padding(4).justifyContent(FlexAlign.SpaceEvenly)
}

@Component
struct MyListItem {
  scroller: ListScroller = new ListScroller();
  @State arr: number[] = [0, 1, 2, 3, 4];
  @State project: number = 0;
  startBuilder ?: ComponentContent<BuilderParams> = undefined;
  endBuilder ?: ComponentContent<BuilderParams> = undefined;
  builderParam = new BuilderParams('delete', this.scroller);

  aboutToAppear(): void {
    this.startBuilder = new ComponentContent(this.getUIContext(), wrapBuilder(itemBuilder), this.builderParam);
    this.endBuilder = new ComponentContent(this.getUIContext(), wrapBuilder(itemBuilder), this.builderParam);
  }

  getStartBuilder() {
    this.startBuilder?.update(new BuilderParams('StartDelete', this.scroller));
    return this.startBuilder;
  }

  getEndBuilder() {
    this.endBuilder?.update(new BuilderParams('EndDelete', this.scroller));
    return this.endBuilder;
  }

  build() {
    ListItem() {
      Text('item' + this.project)
        .width('100%')
        .height(100)
        .fontSize(16)
        .textAlign(TextAlign.Center)
        .borderRadius(10)
        .backgroundColor(0xFFFFFF)
    }
    .transition(TransitionEffect.OPACITY)
    .swipeAction({
      end: {
        builderComponent: this.getEndBuilder(),
        onAction: () => {
          this.getUIContext()?.animateTo({ duration: 1000 }, () => {
            let index = this.arr.indexOf(this.project);
            this.arr.splice(index, 1);
          });
        },
        actionAreaDistance: 56
      },
      start: {
        builderComponent: this.getStartBuilder(),
        onAction: () => {
          this.getUIContext()?.animateTo({ duration: 1000 }, () => {
            let index = this.arr.indexOf(this.project);
            this.arr.splice(index, 1);
          });
        },
        actionAreaDistance: 56
      }
    })
    .padding(5)
  }
}

@Entry
@Component
struct ListItemExample {
  @State arr: number[] = [0, 1, 2, 3, 4];
  private scroller: ListScroller = new ListScroller();

  build() {
    Column() {
      List({ space: 10, scroller: this.scroller }) {
        ListItemGroup() {
          ForEach(this.arr, (project: number) => {
            MyListItem({ scroller: this.scroller, project: project, arr: this.arr })
          }, (item: number) => item.toString())
        }
      }
    }
    .padding(10)
    .backgroundColor(0xDCDCDC)
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/gBWPyQ6hQFyXHPSL1cA1QQ/en-us_image_0000002800111070.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4A62AE5477B19D5E5604051A7E483918CD1510C4EE301149B9D96DEC87F2368)

#### Example 5: Managing the Swipe Action Menu Through ListItemSwipeActionManager

This example demonstrates how to manage the swipe action menu of a list item using [ListItemSwipeActionManager](#listitemswipeactionmanager21), available since API version 21.

```
// xxx.ets
import { BusinessError } from '@kit.BasicServicesKit';
import { FrameNode } from '@kit.ArkUI';

@Entry
@Component
struct ListItemExample5 {
  @Builder
  itemAction(str: string) {
    Row() {
      Button(str).margin(4)
    }.padding(4).justifyContent(FlexAlign.SpaceEvenly)
  }

  build() {
    Flex({ wrap: FlexWrap.Wrap }) {
      Flex({ wrap: FlexWrap.Wrap, justifyContent: FlexAlign.SpaceBetween }) {
        Button('expand start')
          .onClick(() => {
            try {
              let node: FrameNode | null = this.getUIContext().getAttachedFrameNodeById('listItem');
              if (!node) {
                return;
              }
              ListItemSwipeActionManager.expand(node, ListItemSwipeActionDirection.START);
            } catch (error) {
              console.error(`Error expand item. Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
            }
          })
        Button('expand end')
          .onClick(() => {
            try {
              let node: FrameNode | null = this.getUIContext().getAttachedFrameNodeById('listItem');
              if (!node) {
                return;
              }
              ListItemSwipeActionManager.expand(node, ListItemSwipeActionDirection.END);
            } catch (error) {
              console.error(`Error expand item. Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
            }
          })
        Button('collapse')
          .onClick(() => {
            try {
              let node: FrameNode | null = this.getUIContext().getAttachedFrameNodeById('listItem');
              if (!node) {
                return;
              }
              ListItemSwipeActionManager.collapse(node);
            } catch (error) {
              console.error(`Error collapse item. Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}`);
            }
          })
      }
      .margin({ bottom: 10 })

      List({ space: 10 }) {
        ListItem() {
          Text('item')
            .width('100%')
            .height(100)
            .fontSize(16)
            .textAlign(TextAlign.Center)
            .borderRadius(10)
            .backgroundColor(0xFFFFFF)
        }
        .id('listItem')
        .transition(TransitionEffect.OPACITY)
        .swipeAction({
          start: {
            builder: () => {
              this.itemAction('start')
            },
          },
          end: {
            builder: () => {
              this.itemAction('end')
            },
          }
        })
      }
      .height('80%')

    }
    .padding(10)
    .backgroundColor(0xDCDCDC)
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/H5N4fts8Tk2as2NBRK_laA/en-us_image_0000002828550961.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=A242F6580766F896619A3FD57604252C8FC83DD4A62FC4A84EBCFD70E82C379A)
