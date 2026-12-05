---
title: "HdsListItem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdslistitem
fileName: ui-design-hdslistitem
lang: en
section: "Guides and API references > API references > Application Framework > UI Design Kit > ArkTS Components"
updated: "2026-12-02 11:55:51"
---
# HdsListItem

This module allows you to configure the swipe effect of list items and can bear the **HdsListItemCard** component.

**Since:** 6.0.0(20)

#### Modules to Import

```
import { HdsListItem } from '@kit.UIDesignKit';
```

#### Child Components

Not supported

#### Attributes

[Universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) are not supported.

#### Events

[Universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are not supported.

#### HdsListItem

HdsListItem({customItemBuilder?: CustomBuilder, hdsListItemCard?: HdsListItemCardOptions, swipeActionOptions?: HdsSwipeActionOptions | SwipeActionOptions, listItemModifier?: ListItemModifier, menuStyle?: MenuStyle, menuBuilder?: CustomBuilder, isSelected?: boolean, listItemStateStyles?: HdsListItemStateStylesOptions})

**Decorator:** @Component

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Abnormal device behavior:** The styles implemented by this API are inconsistent with the UX specifications for TVs. For example, a focused and hovered component cannot be enlarged, the background color of the focused component does not change, and the text default color within a button is different. This API can work properly for other device types.

**Since:** 6.0.0(20)

| Name | Type | Mandatory | Decorator Type | Description |
| --- | --- | --- | --- | --- |
| customItemBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | @BuilderParam | Custom list item card. |
| hdsListItemCard | [HdsListItemCardOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdslistitemcard#hdslistitemcardoptions) | No | - | List item card. |
| swipeActionOptions | [HdsSwipeActionOptions](#hdsswipeactionoptions) \| [SwipeActionOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem#swipeactionoptions9) | No | - | Options of the animation triggered by swiping. **HdsSwipeActionOptions** represents the horizontal swipe effect type after **HdsListItem** has been encapsulated. **SwipeActionOptions** supports custom horizontal swipe effect types for **ListItem**. |
| listItemModifier | [ListItemModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | - | ListItem style modifier. **Since:** 6.0.1(21) |
| menuStyle | [MenuStyle](#menustyle) | No | @Prop | Preview menu style of the list item. **Since:** 6.1.0(23) |
| menuBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | @BuilderParam | Customized content of the pop-up menu. **Since:** 6.1.0(23) |
| isSelected | boolean | No | @Prop | Whether the list item is selected. The value **true** indicates that the component is selected, **false**: unselected The default value is **false**. **Since:** 6.1.0(23) |
| listItemStateStyles | [HdsListItemStateStylesOptions](#hdslistitemstatestylesoptions) | No | @Prop | Polymorphic style of a list item. **Since:** 26.0.0 |

**Note:**

1. The priority of **customItemBuilder** is higher than that of **hdsListItemCard**. If both **customItemBuilder** and **hdsListItemCard** are set, only **customItemBuilder** takes effect.
2. When menuBuilder is set, menuStyle takes effect.
3. If selectable is set to false in listItemModifier, do not set isSelected to true.

#### HdsSwipeActionOptions

Sets the styles for the icons that appear after swiping.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| icons | Array<[SwipeIconConfigurations](#swipeiconconfigurations)> | No | Yes | Styles of the other three icons besides the delete icon. |
| deleteIconOptions | [DeleteIconOptions](#deleteiconoptions) | No | Yes | Style of the delete icon. |
| fullDeleteOptions | [FullDeleteOptions](#fulldeleteoptions) | No | Yes | Behavior when the swipe distance exceeds the size of the component. |
| deleteTriggerType | [SwipeDeleteTriggerType](#swipedeletetriggertype) | No | Yes | Trigger type of horizontal sliding deletion. Default value: SwipeDeleteTriggerType.NORMAL_TRIGGER **Since:** 6.1.0(23) |
| onStateChange | [OnStateChangeCallback](#onstatechangecallback) | No | Yes | Callback for the status change of the list scrolling out. **Since:** 6.1.0(23) |

#### IconOptions

Sets whether to enable an icon and the icon's accessibility information.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| enable | boolean | No | Yes | Indicates whether to enable an icon. **true**: yes **false**: no The default value is **true**. |
| accessibilityText | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility text of an icon. If a component does not contain text information, it will not be announced by the screen reader when selected. In this case, the screen reader user cannot know which component is selected. To solve this problem, you can set accessibility text for components without text information. When such a component is selected, the screen reader announces the specified accessibility text, informing the user which component is selected. The default value is **""**. |
| accessibilityDescription | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility description of an icon. You can provide comprehensive text explanations to help users understand the operation they are about to perform and its potential consequences, especially when these cannot be inferred from the component's attributes and accessibility text alone. If a component contains both text information and the accessible description, the text is announced first and then the accessible description, when the component is selected. Default value: **"Double-tap to activate"** |
| accessibilityLevel | string | No | Yes | Accessibility level of an icon, which specifies whether this component can be recognized by accessibility services. The options are as follows: **"auto"**: This option is treated as "yes" by the system for this component. **"yes"**: The component can be recognized by accessibility services. **"no"**: The component cannot be recognized by accessibility services. **"no-hide-descendants"**: Neither the component nor its child components can be recognized by accessibility services. Default value: **"auto"** |
| accessibilityRole | [AccessibilityRoleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilityroletype18) | No | Yes | Accessibility component type of the icon. You can modify the component type based on the application requirements to control the reading mode and content of the component in accessibility mode. The default value is AccessibilityRoleType.ROLE_NONE. **Since:** 6.1.0(23) |

#### SwipeIconConfigurations

Sets the styles and functions for icons besides the delete icon that appear after swiping.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| icon | [SwipeIconType](#swipeicontype) | No | No | Icon resource, which can be of the symbol or image type. |
| iconOptions | [IconOptions](#iconoptions) | No | Yes | Options of an icon. |
| backgroundColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Icon background color. |
| onAction | [SwipeActionCallback](#swipeactioncallback) | No | Yes | Tap callback. |

#### DeleteIconOptions

Sets the attributes for the delete icon.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| backgroundColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of the delete icon. |
| iconColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Color of the delete icon. |
| iconOptions | [IconOptions](#iconoptions) | No | Yes | Options of the delete icon. |
| onAction | [SwipeActionCallback](#swipeactioncallback) | No | Yes | Callback upon clicking the deletion icon. |

#### FullDeleteOptions

Sets the horizontal swipe-to-delete attributes of the entire list item.

**Required permissions**: ohos.permission.VIBRATE (This permission is required when enableVibration is set to true. If the permission is not declared, no error will be reported, but the vibration cannot be responded.)

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isFullDelete | boolean | No | Yes | Indicates whether swiping again will delete the corresponding list item. **true**: yes **false**: no The default value is **false**. |
| onFullDeleteAction | [SwipeActionCallback](#swipeactioncallback) | No | Yes | Triggered upon the deletion of a list item. |
| enableVibration | boolean | No | Yes | Whether to enable vibration when the entire list item is deleted by swiping. - true: Vibration is enabled. - false: Vibration is disabled. The default value is **true**. **Since:** 6.1.0(23) |

#### HdsListItemStateStylesOptions

Sets the polymorphic style of a list item.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| selectedBackgroundColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color in the selected state. Default value: **Color.Transparent** |
| normalBackgroundColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color in the normal state. The default value is **Color.Transparent**. |

#### SwipeIconType

type SwipeIconType = SymbolGlyphModifier | ImageOptions

Defines the resource type of icons that appear after swiping.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

**Returns:**

| Type | Description |
| --- | --- |
| [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | Symbol resource type. |
| [ImageOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdslistitemcard#imageoptions) | Image resource type. |

#### MenuStyle

Sets the preview menu style of a list item.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.1.0(23)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| responseType | [ResponseType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#responsetype8) | No | Yes | Response class of the preview menu. |
| menuOptions | [ContextMenuOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#contextmenuoptions10) | No | Yes | Preview menu option information. |

#### SwipeActionCallback

type SwipeActionCallback = () => void

Callback function triggered by a list swipe event.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

#### OnStateChangeCallback

type OnStateChangeCallback = (state: SwipeActionState) => void

Callback function triggered by the change of the list sliding state.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.1.0(23)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| state | [SwipeActionState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem#swipeactionstate11) | Yes | Sliding state of a list item. - If the value is SwipeActionState.COLLAPSED, the item is collapsed, and the operation item is hidden. - If the value is SwipeActionState.EXPANDED, the item is expanded, and the operation item is displayed. - If the value is SwipeActionState.ACTIONING, the item is in the long-distance state. When the HdsListItem enters the long-distance deletion area, the HdsListItem is deleted. |

#### SwipeDeleteTriggerType

Enumerates the types of triggering horizontal swiping to delete a list item.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.1.0(23)

| Name | Value | Description |
| --- | --- | --- |
| NORMAL_TRIGGER | 0 | Horizontal swiping to delete a list item: normal triggering. Normal triggering of horizontal swiping to delete a list item. Triggering threshold: width of the icon + 50% of the remaining list width. |
| EASY_TRIGGER | 1 | Horizontal swiping to delete a list item: easy triggering. The swiping distance required for triggering horizontal swiping to delete a list item is shorter, and the operation is easier to trigger. Triggering threshold: 90% of the icon width + 30% of the remaining list width. |
| NO_TRIGGER | 2 | Horizontal swiping to delete a list item: no triggering. Horizontal swiping to delete a list item is not responded. |

#### Example

Set a list with horizontal swipe animation.

```
import { SymbolGlyphModifier, TextModifier } from '@kit.ArkUI';
import { HdsListItem } from '@kit.UIDesignKit';

@Entry
@Component
struct HdsListItemExample {
  @State dataSource: LazyDataSource<Item> = new LazyDataSource();
  @State dataArr: Array<Item> = [];
  @State EndOffset: number = 0;
  private scroller: Scroller = new Scroller();

  build() {
    Column() {
      List({ space: 10, scroller: this.scroller }) {
        LazyForEach(this.dataSource, (item: Item) => {
          HdsListItem({
            hdsListItemCard: {
              textItem: {
                primaryText: {
                  text: 'Primary Text',
                  modifier: new TextModifier().fontColor(Color.Orange).fontSize(16)
                }
              }
            },
            // Horizontal swiping will have the sticking effect.
            swipeActionOptions: {
              icons: [
                {
                  icon: new SymbolGlyphModifier($r('sys.symbol.share')).fontColor([Color.Red]).fontSize(16),
                  backgroundColor: Color.Green,
                  onAction: () => {
                    console.info('Tap the share button');
                  }
                },
                {
                  icon: new SymbolGlyphModifier($r('sys.symbol.plus_square_on_square')),
                  backgroundColor: Color.Orange,
                  onAction: () => {
                    console.info('Tap the copy button');
                  },
                },
                {
                  icon: new SymbolGlyphModifier($r('sys.symbol.plus_square_dashed_on_square'))
                    .symbolEffect(new BounceSymbolEffect(), true),
                  onAction: () => {
                    console.info('Tap the paste button');
                  }
                }
              ],
              deleteIconOptions: {
                backgroundColor: Color.Red, // Change the background color.
                iconColor: Color.Gray, // Change the color of the trash can.
                onAction: () => {
                  console.info('Tap the delete button');
                } // Tap callback.
              },
              fullDeleteOptions: {
                 isFullDelete: true, // Indicates whether to automatically trigger deletion when the swipe distance exceeds the component size. The default value is false.
                onFullDeleteAction: () => {
                  console.info ('Trigger automatic deletion');
                  this.getUIContext()?.animateTo({
                    duration: 350,
                  }, () => {
                    this.dataSource.deleteItem(item);
                  });
                } // Callback upon deletion.
              }
            }
          })
        }, (item: Item) => item.data)
      }
      .scrollBar(BarState.Off)
      .onDidScroll((scrollOffset: number) => {
        this.EndOffset = scrollOffset
      })
      .margin(10)
      .width('100%')
      .height('100%')
    }
    .backgroundColor('#0D182431')
    .width('100%')
    .height('100%')
  }

  aboutToAppear() {
    for (let i = 0; i < 2; i++) {
      this.dataSource.pushItem(new Item(i + ''));
      this.dataArr.push(new Item(i + ''));
    }
  }
}

class Item {
  constructor(data: string) {
    this.data = data;
  }

  public data: string = '';
}

export class LazyDataSource<T> implements IDataSource {
  private elements: T[];
  private listeners: Set<DataChangeListener>;

  constructor(elements: T[] = []) {
    this.elements = elements;
    this.listeners = new Set();
  }

  public totalCount(): number {
    return this.elements.length;
  }

  public getData(index: number): T {
    return this.elements[index];
  }

  public indexOf(item: T): number {
    return this.elements.indexOf(item);
  }

  public pinItem(item: T, index: number): void {
    this.elements.splice(index, 1);
    this.elements.unshift(item);
    this.listeners.forEach(listener => listener.onDataReloaded());
  }

  public pushItem(item: T) {
    this.elements.push(item);
    this.listeners.forEach(listener => listener.onDataAdd(this.elements.length - 1));
  }

  public deleteItem(item: T): void {
    const index = this.elements.indexOf(item);
    if (index < 0) {
      return;
    }
    this.elements.splice(index, 1);
    this.listeners.forEach(listener => listener.onDataDelete(index));
  }

  public deleteItemByIndex(index: number): void {
    this.elements.splice(index, 1);
    this.listeners.forEach(listener => listener.onDataDelete(index));
  }

  public registerDataChangeListener(listener: DataChangeListener): void {
    this.listeners.add(listener);
  }

  public unregisterDataChangeListener(listener: DataChangeListener): void {
    this.listeners.delete(listener);
  }
}
```

#### Final Effect

The effect of running the code in the preceding example is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/xpw-_SWjTSGugD0_-jH21Q/en-us_image_0000002800271932.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=44C2ECF792D8AD88F194C48C6ECCD92F73CA6C519099BCF88014A3CBB2D8DEF3)
