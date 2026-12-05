---
title: "Creating an Arc List (ArcList) (Recommended for Circular Screens)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-arclist
fileName: arkts-layout-development-create-arclist
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Lists and Grids"
updated: "2026-12-02 11:50:42"
---
# Creating an Arc List (ArcList) (Recommended for Circular Screens)

This component is supported since API version 18. An arc list is a specialized list designed for circular screens. It can efficiently display information in a structured and scrollable form. For details, see [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist).

You can linearly arrange child components, [ArcListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclistitem), vertically within the [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist) component. This allows each item in the **ArcList** to have its own view. To build a complex **ArcList**, you can use [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach) to iterate over a set of list items or combine any number of individual views with the **ForEach** structure. The [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist) component supports various [rendering control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-overview) methods, including conditional rendering, loop rendering, and lazy loading, to generate child components.

#### Creating an ArcList Component

To create an [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist) component, use the following:

```
ArcList({
  initialIndex: 2
}) {
  ArcListItem() {
    // ···
  }
  ArcListItem() {
    // ···
  }
// ···
}
```

[ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist) supports only [ArcListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclistitem) and [custom components](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components) as child components. ArcListItem must be used together with ArcList. When using a custom component, use ArcListItem as the top-level component of the custom component. Do not set attributes and event methods directly on the custom component, because ArcList manages the layout and event handling of child components through ArcListItem. Setting them directly may cause some features to not work properly.

#### Displaying Data in the ArcList Component

The [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist) component displays a collection of items vertically and provides scrolling functionality when items exceed the screen boundaries. This makes it ideal for displaying large datasets. In the simplest form of an **ArcList**, the list items, [ArcListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclistitem), are statically created within the **ArcList**.

```
import { ArcList, ArcListItem, ArcListAttribute, ArcListItemAttribute, LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
export struct ArcListShow {
  build() {
    NavDestination() {
      Column({ space: 12 }) {
        // ...
          ArcList({ initialIndex: 2 }) {
            ArcListItem() {
              Row() {
                Image($r('app.media.wlan')).width('99px').height('99px')
                  .borderRadius('50px').margin({ left: 7 })
                Column() {
                  Text($r('app.string.ArcListStyles_wlan')).fontSize('38px').fontColor('#FFFFFFFF')
                  Text($r('app.string.ArcListStyles_open')).fontSize('20px').fontColor('#FFFFFFFF')
                }.width('190px')

                Image($r('app.media.ic_settings_arrow')).width('92px').height('92px')
                  .borderRadius('50px')
              }
            }
            .borderRadius('65px')
            .width('414px')
            .height('129px')
            .backgroundColor('#26FFFFFF')

            ArcListItem() {
              Row() {
                Image($r('app.media.blueTooth')).width('99px').height('99px')
                  .borderRadius('50px').margin({ left: 7 })
                Column() {
                  Text($r('app.string.ArcListStyles_blue')).fontSize('38px').fontColor('#FFFFFFFF')
                  Text($r('app.string.ArcListStyles_open')).fontSize('20px').fontColor('#FFFFFFFF')
                }.width('190px')

                Image($r('app.media.ic_settings_arrow')).width('92px').height('92px')
                  .borderRadius('50px')
              }
            }
            .borderRadius('65px')
            .width('414px')
            .height('129px')
            .backgroundColor('#26FFFFFF')

            ArcListItem() {
              Row() {
                Image($r('app.media.mobileData')).width('99px').height('99px')
                  .borderRadius('50px').margin({ left: 7 })
                Column() {
                  Text($r('app.string.ArcListStyles_net')).fontSize('38px').fontColor('#FFFFFFFF')
                }.width('190px')

                Image($r('app.media.ic_settings_arrow')).width('92px').height('92px')
                  .borderRadius('50px')
              }
            }
            .borderRadius('65px')
            .width('414px')
            .height('129px')
            .backgroundColor('#26FFFFFF')

            ArcListItem() {
              Row() {
                Image($r('app.media.ic_settings_more_connections')).width('99px').height('99px')
                  .borderRadius('50px').margin({ left: 7 })
                Column() {
                  Text($r('app.string.ArcListStyles_connect')).fontSize('38px').fontColor('#FFFFFFFF')
                }.width('190px')

                Image($r('app.media.ic_settings_arrow')).width('92px').height('92px')
                  .borderRadius('50px')
              }
            }
            .borderRadius('65px')
            .width('414px')
            .height('129px')
            .backgroundColor('#26FFFFFF')

            ArcListItem() {
              Row() {
                Image($r('app.media.displayAndBrightness')).width('99px').height('99px')
                  .borderRadius('50px').margin({ left: 7 })
                Column() {
                  Text($r('app.string.ArcListStyles_light')).fontSize('38px').fontColor('#FFFFFFFF')
                }.width('190px')

                Image($r('app.media.ic_settings_arrow')).width('92px').height('92px')
                  .borderRadius('50px')
              }
            }
            .borderRadius('65px')
            .width('414px')
            .height('129px')
            .backgroundColor('#26FFFFFF')
          }
          .width('466px')
          .height('466px')
          .space(LengthMetrics.px(10))
          .borderRadius('233px')
          .backgroundColor(Color.Black)
        }
      // ...
    }
    .backgroundColor('#f1f2f3')
    // Replace $r('app.string.ArcListShow_title') with the actual resource file. In this example, the value in the resource file is "Displaying Data in ArcList."
    .title($r('app.string.ArcListShow_title'))
  }
}
```

**Figure 1** Displaying data in the ArcList component

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/8P4mHQDnTH6wReufxjphAQ/en-us_image_0000002800269008.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=09EB1B023B28E4DEAB0A8F26A05A5FCCD864036D6ADB0C9ADAB0A28E5139FF15)

#### Iterating ArcList Content

Typically, applications dynamically create lists from data collections. Using [loop rendering](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach), you can iterate over the data source to create corresponding components during each iteration, thereby reducing code complexity.

ArkTS provides component loop rendering capabilities using [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach). For example, in a simple contacts list, contact names and profile picture data are stored in a **contacts** array using a **Contact** class structure. By using [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach) with nested [ArcListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclistitem), you can replace multiple similar, flat-laid-out **ArcListItem** components, reducing redundant code and making your code more concise and efficient.

```
import { ArcList, ArcListAttribute, ArcListItemAttribute, ArcListItem, LengthMetrics } from '@kit.ArkUI';
import { util } from '@kit.ArkTS';
import { common } from '@kit.AbilityKit';

class Contact {
  key: string = util.generateRandomUUID(true);
  name: ResourceStr;
  icon: Resource;

  constructor(name: ResourceStr, icon: Resource) {
    this.name = name;
    this.icon = icon;
  }
}

@Entry
@Component
export struct ArcListContents {
  @State private contacts: Array<object> = [
    // Replace $r('app.string.xxx') with the actual resource file.
    new Contact($r('app.string.name_xiaohong'), $r('app.media.ic_contact')),
    new Contact($r('app.string.name_xiaolan'), $r('app.media.ic_contact')),
    new Contact($r('app.string.name_xiaowang'), $r('app.media.ic_contact')),
    new Contact($r('app.string.name_xiaoli'), $r('app.media.ic_contact')),
    new Contact($r('app.string.name_xiaoming'), $r('app.media.ic_contact'))
  ];

  build() {
    NavDestination() {
      Column({ space: 12 }) {
        // ...
          ArcList({ initialIndex: 2 }) {
            ForEach(this.contacts, (item: Contact) => {
              ArcListItem() {
                Row() {
                  Image(item.icon)
                    .width(40)
                    .height(40)
                    .margin(10)
                    .backgroundColor('#FF9CC998')
                    .borderRadius(20)
                  Text(item.name).fontSize('38px').fontColor('#FFFFFFFF')
                }
                .width('100%')
                .justifyContent(FlexAlign.Start)
              }
              .borderRadius('65px')
              .width('410px')
              .height('130px')
              .backgroundColor('#26FFFFFF')
            }, (item: Contact) => JSON.stringify(item))
          }
          .space(LengthMetrics.px(10))
          .width('466px')
          .height('466px')
          .borderRadius('233px')
          .backgroundColor(Color.Black)
        }
        // ...
    }
    .backgroundColor('#f1f2f3')
    // Replace $r('app.string.ArcListContents_title') with the actual resource file. In this example, the value in the resource file is "Iterating ArcList Content."
    .title($r('app.string.ArcListContents_title'))
  }
}
```

**Figure 2** Iterating ArcList content

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/AIkiXZNcTuuI5dO5o3cO5g/en-us_image_0000002800269024.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE9084487A3100DA2C35CC351401BA3BDA3EE15488AAF74275BAC6E44BF37F75)

#### Customizing the ArcList Style

#### Setting a Custom Header

You can add a custom header to an ArcList using the [header](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist#arklistoptions) parameter.

1. Construct the custom header component, **customHeader**.
  ```
  @Builder
  function customHeader() {
    Column() {
      Text($r('app.string.ArcListCrown_set'))
        .fontColor('#FFFFFFFF')
        .fontSize('19fp')
    }
  }
  ```
2. Wrap the custom header component. This step is required because the [header](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist#arklistoptions) parameter expects a [ComponentContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentcontent) type.
  ```
  context: UIContext = this.getUIContext();
  arcListHeader: ComponentContent<Object> = new ComponentContent(this.context, wrapBuilder(customHeader));
  ```
3. Set the **arcListHeader** to the **ArcList** component using the [header](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist#arklistoptions) parameter.
  ```
  ArcList({ header: this.arcListHeader }) {
    ArcListItem() {
      // ...
    }
    // ...
  
    ArcListItem() {
      // ...
    }
    // ...
  }
  ```

**Figure 3** Setting a custom header

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/c00dQVBdSeuNDAKhDGrz8A/en-us_image_0000002800109086.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=A25895529F26F694FB7DA885A77C40F8C2AE900F400F23CC9941FDE836B0075F)

#### Setting the List Item Spacing

When initializing the **ArcList** component, you can use the [space](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist#space) attribute to add spacing between list items. For example, to add a vertical spacing of 30 px between list items:

```
ArcList({ initialIndex: 2 }) {
  // ...
}
.space(LengthMetrics.px(30))
```

**Figure 4** Setting the list item spacing

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/AWWpKlfWS5C_moYzS89CQA/en-us_image_0000002828548981.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=F436513151300C298A5CC2544B9FCD2635A6C1AF78CA1025414337E0841146A2)

#### Disabling Auto-Scaling for List Items

By default, items in an **ArcList** component automatically scale when they are near the top or bottom edges. However, in some cases, you might not want this scaling effect. To disable it, set the [autoScale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclistitem#autoscale) attribute of [ArcListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclistitem) to **false**. For example, as shown in Figure 5, the **Network** and **Display** list items do not scale regardless of their position after the **autoScale** attribute is disabled.

```
ArcListItem() {
  // ...
}
.autoScale(false)
```

**Figure 5** Disabling auto-scaling for list items

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/ZptdqLEwSYCWdzfUCi7y4g/en-us_image_0000002828668907.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=F07C6EFD6945E9C7AD24D3063BD54021FEF55DCC0B6C0AFE06631F4FF5310CBA)

#### Adding a Built-in Scrollbar

When the height of the list items exceeds the screen height, the **ArcList** component can scroll vertically. To help users quickly navigate, a scrollbar can be provided to allow rapid scrolling through the list, as shown in Figure 6.

When using the [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist) component, you can control the display of the scrollbar using the [scrollBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist#scrollbar) attribute. The value of **scrollBar** is of type [BarState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#barstate). When set to **BarState.Auto**, the scrollbar is displayed as needed. In this mode, the scrollbar appears when the user touches the scrollbar area, allowing for up and down dragging to quickly scroll through the content. The scrollbar also thickens during dragging for better visibility. If the user takes no action, the scrollbar automatically disappears after 2 seconds. You can customize the scrollbar style, using the [scrollBarWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist#scrollbarwidth) attribute to set its width in the pressed state and the [scrollBarColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist#scrollbarcolor) attribute to set its color.

```
ArcList({ header: this.arcListHeader }) {
  // ...
}
.scrollBar(BarState.Auto)
.scrollBarWidth(LengthMetrics.px(10))
.scrollBarColor(ColorMetrics.numeric(Color.White))
```

**Figure 6** Built-in scrollbar of the ArcList component

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/OeEPLjYZQtCHDtyepQFQLA/en-us_image_0000002800269026.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE0E041AD504FBC5E18494E3A18D47F875E6E9AA291329F40B1FC51EB65BB730)

#### Adding an External Scrollbar: ArcScrollBar

To add an external scrollbar to an [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist), you can use the [ArcScrollBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-arcscrollbar) component. By binding both the **List** and **ScrollBar** components to the same [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) object, you can ensure they stay synchronized.

1. Create a [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) object named **arcListScroller**.
  ```
  private arcListScroller: Scroller = new Scroller();
  ```
2. Bind the **arcListScroller** object to the **ArcList** component using the [scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist#arklistoptions) parameter.
  ```
  // Use arcListScroller to initialize the scroller parameter to bind it with the ArcList component.
  ArcList({ scroller: this.arcListScroller, header: this.arcListHeader }) {
    // ...
  }
  ```
3. Bind the **arcListScroller** object to the **ArcScrollBar** component using the [scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-arcscrollbar#arcscrollbaroptions) parameter.
  ```
  // Use arcListScroller to initialize the scroller parameter to bind it with the ArcScrollBar component.
  ArcScrollBar({ scroller: this.arcListScroller })
  ```

**Figure 7** External scrollbar of the ArcList component

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/pgfxq6BJSIqVW9R4qP98MQ/en-us_image_0000002800109088.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=1027F10D1660E14B11DBCFC3316784CBFF95494FF04B8F28D5D659281856950F)

The [ArcScrollBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-arcscrollbar) component can also be used with other scrollable components such as [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid), [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll), and [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow).

#### Interacting with ArcAlphabetIndexer

Applications often need to monitor changes in the scroll position of a list and respond accordingly, or quickly navigate to specific sections by adjusting the scroll position. For example, in a contacts list, as the list scrolls through different sections (for example, from "A" to "B"), the external index bar should update to reflect the current letter. When a user selects an index item (for example, "C"), the list should jump to the corresponding section. To achieve this functionality, you can use the [ArcAlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arc-alphabet-indexer) component.

As shown in Figure 8, when the list scrolls from contacts starting with "A" to those starting with "B," the external index bar should also update from the selected "A" state to the selected "B" state. This can be achieved by listening for the [onScrollIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist#onscrollindex) event of the [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist) component. When an index item "C" is clicked, the list should jump to the contacts starting with "C." This can be achieved by listening for the [onSelect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arc-alphabet-indexer#onselect) event of the [ArcAlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arc-alphabet-indexer) component.

During list scrolling, the corresponding letter position **indexerIndex** in the alphabet index bar is recalculated based on the current index position **centerIndex** of the list. Since the [ArcAlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arc-alphabet-indexer) component sets the selected item index through the [selected](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arc-alphabet-indexer#selected) attribute, a change in **indexerIndex** triggers the [ArcAlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arc-alphabet-indexer) component to re-render, thereby displaying the corresponding letter in the selected state.

When an index item is selected, the selected item index (**index**) is used to recalculate the corresponding position in the list. The list is then scrolled to that position using the [scrollToIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrolltoindex) API of the bound scroller (**arcListScroller**). The [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist) component can be bound to a [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) (scroller) object using the [scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist#arklistoptions) parameter.

```
import { ArcList, ArcListAttribute, ArcListItemAttribute, ArcListItem, LengthMetrics } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';

// ...
const alphabets: string[] = [
  '#', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N',
  'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
];

@Entry
@Component
export struct ArcListArcIndexerBar {

  // ...
  // Index of the selected item in the index bar
  @State indexerIndex: number = 0;
  // Scroll controller bound to the list
  private arcListScroller: Scroller = new Scroller();

  // ...

  build() {
    // ...
          Stack({alignContent: Alignment.End}) {
            ArcList({ initialIndex: 0, header:this.tabBar1, scroller:this.arcListScroller }) {
              // ...
            }
            // ...
            .onScrollIndex((firstIndex: number, lastIndex: number, centerIndex: number) => {
              // Recalculate the position of the corresponding index bar this.indexerIndex based on the index value to which the list scrolls.
              let contact = this.contacts[centerIndex] as Contact;
              let firstChar = contact.firstChar;
              this.indexerIndex = alphabets.indexOf(firstChar);
            })
            // ...
            // ArcAlphabetIndexer component
            ArcAlphabetIndexer({ arrayValue: alphabets, selected: this.indexerIndex})
              .selected(this.indexerIndex!!)
              .onSelect((index: number) => {
                // Scroll the list to the corresponding position when an index item is selected.
                this.indexerIndex = index;
                const selectedLetter = alphabets[index];
                let targetIndex = -1;
                for (let i = 0; i < this.contacts.length; i++) {
                  const contact = this.contacts[i] as Contact;
                  if (contact.firstChar === selectedLetter) {
                    targetIndex = i;
                    break;
                  }
                }
                if (targetIndex >= 0) {
                  this.arcListScroller.scrollToIndex(targetIndex);
                }
              })
              // ...
          }
          // ...
  }
}
```

**Figure 8** Interaction between the ArcList and ArcAlphabetIndexer

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/mo_i6xPcSSeX-FY9i1-sTQ/en-us_image_0000002828548983.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=689D6A2275AAAE8450945341EACF0CC965D6F28641D814DD0CF1DA5F89E26CDF)

#### Responding to Swipe on List Items

To enable swipe gestures on list items in the [ArcListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclistitem) component, you can use the [swipeAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclistitem#swipeaction) attribute of **ArcListItem**. This attribute requires a [SwipeActionOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem#swipeactionoptions9) object with **start** and **end** parameters. Here, **start** defines the swipe action item displayed on the start edge of the list item when the item is swiped right, while **end** defines the swipe action item displayed on the end edge of the list item when the item is swiped left.

In the contact list, the **end** parameter specifies the custom component that slides out from the end edge when an [ArcListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclistitem) is swiped left, that is, the delete button. When initializing the **end** method, the index of the swiped list item is passed to the delete button component. When the user taps the delete button, the data corresponding to the list item can be removed based on the data index, thereby implementing the swipe-to-delete feature.

1. Build the component that appears from the end edge when the list item is swiped left.
  ```
  @Builder
  itemEnd(item: Contact) {
    // Build the component that appears from the end edge when the list item is swiped left.
    Button({ type: ButtonType.Circle }) {
      Image($r('app.media.ic_public_delete_filled'))
        .width(20)
        .height(20)
    }
    .width(20)
    .height(20)
    .backgroundColor(Color.Black)
    .onClick(() => {
      this.getUIContext()?.animateTo({
        duration: 1000,
        curve: Curve.Smooth,
        iterations: 1,
        playMode: PlayMode.Normal,
      }, () => {
        // this.contacts is the data source. The indexOf API obtains the index of the item to be deleted.
        let index = this.contacts.indexOf(item);
        // Remove the specified data item from the data source.
        this.contacts.splice(index, 1);
      })
    })
  }
  ```
2. Bind the [swipeAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclistitem#swipeaction) attribute to the **ArcListItem** that can be swiped left.
  ```
  // When constructing an ArcList component, use ForEach to render list items based on the data source this.contacts.
  ArcListItem() {
  // ···
  }
  .swipeAction({
    end: {
      // index is the index of the arc list item.
      builder: () => {
        this.itemEnd(item);
      },
    }
  }) // Set the swipe action.
  ```

**Figure 9** Swipe-to-delete feature

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/yQuxOb6ISPeAskI_eWp1cA/en-us_image_0000002828668909.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=3828ADFAF70D253D99E31AEFFD4210970E45AEC5DF6BB01E2870225F24632564)

#### Handling Long Lists

While [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach) is suitable for short lists, using it for long lists with a large number of items can significantly slow down page loading, as it loads all items at once. Therefore, for better list performance, use [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach) instead to implement on-demand iterative data loading. For details about the implementation, see the example in [LazyForEach: Lazy Data Loading](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach).

When the list is rendered in lazy loading mode, to improve the list scrolling experience and minimize white blocks during list scrolling, you can use the [cachedCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist#cachedcount) attribute of the [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist) component. This attribute sets the number of cached list items and is valid only in [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach).

```
ArcList() {
  // ···
}.cachedCount(3)
```

- A greater **cachedCount** value may result in higher CPU and memory overhead of the UI. Adjust it based on actual scenarios, balancing performance and user experience.
- When data lazy loading is used in the list, list items other than those in the display area and the cached items before and after will be destroyed.

#### Responding to Digital Crown Rotations

On wearable devices, the **ArcList** component can respond to digital crown rotations when it is in focus. Users can scroll through the list items by rotating the crown. To make the **ArcList** the default focus on the page and enable it to respond to crown rotations, you can use the following [focus control](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus) attributes:

Setting only the default focus-related attributes does not guarantee that ArcList gains focus. ArcList must also contain a focusable leaf node component. For details, see [Setting Whether a Component Can Gain Focus](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#setting-whether-a-component-is-focusable).

```
ArcList({
  initialIndex: 2,
}) {
// ···
}
// Enable focus for the ArcList component.
.focusable(true)
// Allow the ArcList component to gain focus on touch.
.focusOnTouch(true)
// Set the ArcList component as the default focus on the page.
.defaultFocus(true)
```

You can also adjust the sensitivity of the digital crown response using the [digitalCrownSensitivity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist#digitalcrownsensitivity) attribute. This allows you to fine-tune the responsiveness based on the amount of data in the list. For lists with more items, you might want to increase the sensitivity, while for lists with fewer items, you can decrease it.

```
ArcList({
  initialIndex: 2,
}) {
// ···
}
// ···
.digitalCrownSensitivity(CrownSensitivity.MEDIUM)
```
