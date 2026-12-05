---
title: "Creating a List (List)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-list
fileName: arkts-layout-development-create-list
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Lists and Grids"
updated: "2026-12-02 11:50:24"
---
# Creating a List (List)

#### Overview

A list is a container that displays a collection of items. If the list items go beyond the screen, the list can scroll to reveal the content off the screen. The list is applicable for presenting similar data types or data type sets, such as images and text. Some common lists seen in applications are the contacts list, playlist, and shopping list.

You can use lists to easily and efficiently display structured, scrollable information. Specifically, you can provide a single view of rows or columns by arranging the [ListItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitemgroup) or [ListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem) child components linearly in a vertical or horizontal direction in the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component, or use [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach) to iterate over a group of rows or columns, or mix any number of single views and **ForEach** structures to build a list. The **List** component supports the generation of child components in various [rendering](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-overview) modes, including [conditional rendering](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-ifelse), rendering of repeated content, and [lazy data loading](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach).

On devices with circular screens, the [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist) component is recommended. For details, see [Creating an Arc List (ArcList)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-arclist).

The examples in each of the following steps are code snippets. You can click the link at the bottom right of the sample code to obtain the complete sample codes.

#### Layout and Constraints

A list automatically arranges child components in the direction it scrolls. Adding or removing child components from the list will trigger re-arrangement of the child components.

As shown in the following figure, in a vertical list, **ListItemGroup** or **ListItem** components are automatically arranged vertically.

**ListItemGroup** is used to display list data by group. Its child component is also **ListItem**. **ListItem** represents a list item, which can contain a single child component.

**Figure 1** Relationships between List, ListItemGroup, and ListItem

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/d1StIL-TQgaAOluyy3NYJw/en-us_image_0000002828548965.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FC430BFF549F3C2C5173A5E27D4EDD8996ADCCBD36BE47BB13B028DCEAD173C)

A **List** component can contain only **ListItemGroup** or **ListItem** as its child components. **ListItemGroup** and **ListItem** must be used together with **List**.

#### Layout

In addition to providing vertical and horizontal layout support with adaptive scrolling for off-screen content, the **List** component also offers the capability of adapting to the number of rows in the cross axis direction.

When used in vertical layout, the list can contain one or more scrollable columns, as shown below.

**Figure 2** Vertical scrolling list (left: one column; right: multiple columns)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/05dSSJ6ySCChWZ62NidolA/en-us_image_0000002800109066.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=C78B037ED3C30AEDA0FF5F2D31C1DF89CCB168D0CC92E14A587AC91FCD4C5021)

When used in horizontal layout, the list can contain one or more scrollable rows, as shown below.

**Figure 3** Horizontal scrolling list (left: one column; right: multiple columns)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/uNRHydSuTTKoTim3QTIDoA/en-us_image_0000002828668891.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=A38B4804D307C2FE969E84619E8F112D33AD4E818505E99C08CF8D3C242062E2)

While **Grid** and **WaterFlow** can also create single-column and multi-column layouts, there are scenarios where the **List** is the more suitable choice. Specifically, if your layout design requires columns of equal width and items do not need to span rows or columns, opt for the **List**.

#### Constraints

The main axis direction of a list refers to the direction in which the child component columns are laid out and in which the list scrolls. An axis perpendicular to the main axis is referred to as a cross axis, and the direction of the cross axis is perpendicular to a direction of the main axis.

As shown below, the main axis of a vertical list is in the vertical direction, and the cross axis is in the horizontal direction. The main axis of a horizontal list is in the horizontal direction, and the cross axis is in the vertical direction.

**Figure 4** Main axis and cross axis of the list

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/434tpucVR26-0WTCAxW9dA/en-us_image_0000002800269010.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9AEC5E0FD2074D276D2952C91C6E795F63F0CC87C59CFB64EDC3357D56B965D)

If a size is set for the main axis or cross axis of the **List** component, it is used as the size of the component in the corresponding direction.

If no size is set for the main axis of the **List** component, the size of the **List** component in the main axis direction automatically adapts to the total size of its child components, as long as the total size of the child components in the main axis direction does not exceed the size of the parent component of **List**.

In the example shown below, no height is set for vertical list B, and the height of its parent component A is 200 vp. If the total height of all child components C is 150 vp, the height of list B is 150 vp.

**Figure 5** Main axis height constraint example 1 (A: parent component of List; B: List component; C: all child components of List)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/mpU4Eas5TiK-axHk8bVpyA/en-us_image_0000002800109070.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFDBE387F7E3F5C5DBF38C3288FF68D0F6E7C80C86B4DA1DE037A992DA8A2FE4)

If the total size of the child components in the main axis direction is greater than the size of the parent component of **List**, the size of the **List** component in the main axis direction automatically adapts to the size of its parent component.

In the example shown below, still no height is set for vertical list B, and the height of its parent component A is 200 vp. If the total height of all child components C is 300 vp, the height of list B is 200 vp.

**Figure 6** Main axis height constraint example 2 (A: parent component of List; B: List component; C: all child components of List)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/3NSxbzjHQRaoLj_gntETjA/en-us_image_0000002828548967.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=85DDB0496217A1F10080E293976E45853E0749C7A45241AB9B31C4366AA1C3EB)

If no size is set for the cross axis of the **List** component, the size of the **List** component in the cross axis direction automatically adapts to the size of its parent component.

#### Developing the Layout

#### Setting the Main Axis Direction

By default, the main axis of the **List** component runs in the vertical direction. This means that you can create a vertical scrolling list without the need to manually set the list direction.

To create a horizontal scrolling list, set the [listDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#listdirection) attribute to **Axis.Horizontal**. The default value of **listDirection** is **Axis.Vertical**.

```
List(
  // ···
) {
  // ···
}
.listDirection(Axis.Horizontal)
```

#### Setting the Cross Axis Layout

The cross axis layout of the **List** component can be set using the [lanes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#lanes9) and [alignListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#alignlistitem9) attributes. The **lanes** attribute controls the number of list items along the cross axis, and the **alignListItem** attribute controls the alignment mode of child components along the cross axis.

The **lanes** attribute of the **List** component is usually used to adaptively construct lists with different numbers of rows or columns for devices of different sizes, enabling one-time development for multi-device deployment. Its value type is number or [LengthConstrain](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#lengthconstrain). If you are building a two-column vertical list shown on the right in Figure 2, set the **lanes** attribute to **2**. The default value of **lanes** is **1**.

```
List(
  // ···
) {
  // ···
}
.lanes(2)
```

If set to a value of the LengthConstrain type, the **lanes** attribute determines the number of rows or columns based on the LengthConstrain settings and the size of the **List** component.

```
@Entry
@Component
export struct ListLayout {
  @State egLanes: LengthConstrain = { minLength: 200, maxLength: 300 };
  build() {
    // ···
          List(
            // ···
          ) {
            // ···
          }
          .lanes(this.egLanes)
        // ···
  }
}
```

For example, if the **lanes** attribute is set to **{ minLength: 200, maxLength: 300 }** for a vertical list, then:

- When the list width is 300 vp, the list contains one column because **minLength** is 200 vp.
- When the list width changes to 400 vp, which is twice that of the **minLength** value, the list is automatically adapted to two-column.

With regard to a vertical list, when the **alignListItem** attribute is set to **ListItemAlign.Center**, list items are center-aligned horizontally; when the **alignListItem** attribute is at its default value **ListItemAlign.Start**, list items are aligned toward the start edge of the cross axis in the list.

```
List(
  // ···
) {
  // ···
}
// ···
.alignListItem(ListItemAlign.Center)
```

#### ListItem Lifecycle Management

#### Creating ListItem Components with ForEach

When a **List** component is created, all **ListItem** components are created immediately, but their behavior varies by area:

Visible area: **ListItem** components are laid out during the first frame.

Preload area: **ListItem** components are laid out during idle time.

Outside the preload area: Only the **ListItem** containers are created; their child components are not created.

During scrolling, the **ListItem** components entering the preload and visible areas create their child components and complete layout, and the **ListItem** components leaving these areas are not destroyed.

**Figure 7** Lifecycle of ListItem components created using ForEach

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/e513jK81RqyKHkEQtXmgUg/en-us_image_0000002828668893.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE504C139BBB5E13CC99E01862AAD713E2BB35485D8E4672C2E6F8FC25344C4D)

#### Creating ListItem Components with LazyForEach

When a **List** component is created:

Visible area: **ListItem** components are created and laid out immediately. Preload area: **ListItem** components are created and laid out during idle time but not mounted to the component tree. Outside the preload area: No **ListItem** components are created.

When a **List** component is scrolled, **ListItem** components that enter the preload area and the visible area are created and laid out. During the creation of a **ListItem**, if the **ListItem** contains a [custom component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components) marked with @Reusable, it is preferentially reused from the cache pool. **ListItem** components that scroll out of the preload area and the visible area are destroyed. If they contain custom components marked with @Reusable, those components are recycled and added to the cache pool.

**Figure 8** Lifecycle of ListItem components created using LazyForEach

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/xWaZBLeuQGSiEuK8597dIA/en-us_image_0000002800269012.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=166AC3F43CB133CE619C2DBBACA5DE8BC7FF0086ED70784C895266BE3EFFBC9B)

#### Creating ListItem Components with Repeat

**With virtualScroll Enabled**

When a **List** component is created and **Repeat** is used with [virtualScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-repeat#virtualscroll) enabled to generate **ListItem** components:

Visible area: **ListItem** components are created and laid out immediately. Preload area: **ListItem** components are created and laid out during idle time of the rendering thread, and then mounted to the component tree. Outside the preload area: No **ListItem** components are created.

During scrolling, for **ListItem** components entering the preload and visible areas, the system first attempts to reuse components from cache pool. If no components are unavailable in the cache pool, the system creates **ListItem** components and lays them out. **ListItem** components leaving the preload and visible areas are recycled into the cache pool.

**Figure 9** Lifecycle of ListItem components created using Repeat with virtualScroll enabled

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/1fsB89wKSWimG_dIk4IZoQ/en-us_image_0000002800109072.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=42136577199743CD3DFED3AD59F9F051F10522535F084D824B10FAE6AD699148)

**With virtualScroll Disabled**

When a **List** component is created, all **ListItem** components are created immediately, but their behavior varies by area:

Visible area: **ListItem** components are laid out during the first frame.

Preload area: **ListItem** components are laid out during idle time.

Outside the preload area: No layout is performed.

During scrolling, the **ListItem** components in the preload and visible areas are laid out; the **ListItem** components leaving these areas are not destroyed.

**Figure 10** Lifecycle of ListItem components created using Repeat with virtualScroll disabled

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/iDhlLmezQMO8df_hVN03tg/en-us_image_0000002828548969.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F086E73A6CF4628B5BB3B6024D6F05E91E7FA610E842D7BB13483F1C7103286)

#### Displaying Data in the List

The list displays a collection of items horizontally or vertically and can scroll to reveal content off the screen. In the simplest case, a **List** component is statically made up of **ListItem** components.

**Figure 11** Example of a city list

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/quDUPIuKTg2NSzzHd8ag2Q/en-us_image_0000002828668895.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6C6438E24134C19AD08D5DBD7C60CA12D7115D3E1AD8BC460219C921C65C0D0)

```
@Entry
@Component
export struct DataInList {
  build() {
    // ···
          List() {
            ListItem() {
              // The value in the app.string.city_beijing resource file is 'Beijing.'
              Text($r('app.string.city_beijing'))
                .fontSize(24)
            }

            ListItem() {
              // The value in the app.string.city_hangzhou resource file is 'Hangzhou.'
              Text($r('app.string.city_hangzhou'))
                .fontSize(24)
            }

            ListItem() {
              // The value in the app.string.city_shanghai resource file is 'Shanghai.'
              Text($r('app.string.city_shanghai'))
                .fontSize(24)
            }
          }
          .backgroundColor('#FFF1F3F5')
          .alignListItem(ListItemAlign.Center)
        // ···
  }
}
```

Each **ListItem** component can contain only one root child component. Therefore, it does not allow for child components in tile mode. If tile mode is required, encapsulate the child components into a container or create a custom component.

**Figure 12** Example of a contacts list

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/C19ea522Rw6SyPllLlkMsA/en-us_image_0000002800269014.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2327E3D9FCEFC6AA73C8DE93557C1867B9E5D7D819F196854F80C3531A488598)

As shown above, as a list item, each contact has a profile picture and a name. To present it, you can encapsulate **Image** and **Text** components into a **Row** container.

```
List() {
  ListItem() {
    Row() {
      // app.media.iconE is a custom resource.
      Image($r('app.media.iconE'))
        .width(40)
        .height(40)
        .margin(10)

      // The value in the app.string.peopleOne resource file is 'Tom.'
      Text($r('app.string.peopleOne'))
        .fontSize(20)
    }
  }

  ListItem() {
    Row() {
      // app.media.iconF is a custom resource.
      Image($r('app.media.iconF'))
        .width(40)
        .height(40)
        .margin(10)

      // The value in the app.string.peopleTwo resource file is 'Tracy.'
      Text($r('app.string.peopleTwo'))
        .fontSize(20)
    }
  }
}
```

#### Iterating List Content

Compared with a static list, a dynamic list is more common in applications. For dynamic lists, you can use [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach) to obtain data from the data source and create components for each data item, thereby reducing code complexity.

ArkTS provides component loop rendering capabilities using [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach). For example, when creating a contacts list, you can store the contact name and profile picture data in a **Contact** class structure to the **contacts** array, and nest **ListItem** components in **ForEach**, thereby reducing repeated code needed for tiling similar **ListItem** components.

```
import { util } from '@kit.ArkTS';

class Contact {
  public key: string = util.generateRandomUUID(true);
  public name: ResourceStr;
  public icon: Resource;

  constructor(name: ResourceStr, icon: Resource) {
    this.name = name;
    this.icon = icon;
  }
}

@Entry
@Component
export struct ListIteration {
  private contacts: Array<Contact> = [

    // The value in the app.string.peopleOne resource file is 'Tom', and app.media.iconA is a custom resource.
    new Contact($r('app.string.peopleOne'), $r('app.media.iconA')),
    // The value in the app.string.peopleTwo resource file is 'Tracy', and app.media.iconB is a custom resource.
    new Contact($r('app.string.peopleTwo'), $r('app.media.iconB'))
  ];

  build() {
    // ...
          List() {
            ForEach(this.contacts, (item: Contact) => {
              ListItem() {
                Row() {
                  Image(item.icon)
                    .width(40)
                    .height(40)
                    .margin(10)
                  Text(item.name).fontSize(20)
                }
                .width('100%')
                .justifyContent(FlexAlign.Start)
              }
            }, (item: Contact) => JSON.stringify(item))
          }
          .width('100%')
          // ...
  }
}
```

In the **List** component, **ForEach** can be used to render **ListItemGroup** items as well as **ListItem** items. For details, see [Adding Grouping Support](#adding-grouping-support).

#### Customizing the List Style

#### Setting the Spacing

When initializing the **List** component, use the **space** parameter of [ListOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#listoptions18) to configure spacing between list items. In the following example, a 10 vp spacing is added between list items along the main axis:

```
List({ space: 10 }) {
  // ···
}
```

#### Adding Dividers

Dividers are used to separate UI elements so that individual elements are easier to identify. Take the system settings scenario as an example (as shown in the following figure): the left side of each list item is an icon (such as the Bluetooth icon), the right side is a text description, and the divider is below the text.

**Figure 13** Using dividers between the setting items

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/ls9HVm5MRTyuEQ865nG9Fg/en-us_image_0000002800109074.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=82B2C7D06CB4D9B3D16DC4579860727FAE97E4F53F0E8680C9B720340074DBF7)

To add dividers between list items, use the [divider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#divider) attribute together with the following style attributes:

**strokeWidth** and **color**: stroke width and color of the divider, respectively.

**startMargin** and **endMargin**: distance between the divider and the start edge and end edge of the list, respectively.

```
class DividerTmp {
  public strokeWidth: Length = 1;
  public startMargin: Length = 60;
  public endMargin: Length = 10;
  public color: ResourceColor = '#ffe9f0f0';

  constructor(strokeWidth: Length, startMargin: Length, endMargin: Length, color: ResourceColor) {
    this.strokeWidth = strokeWidth;
    this.startMargin = startMargin;
    this.endMargin = endMargin;
    this.color = color;
  }
}

@Entry
@Component
export struct CustomListStyle {
  @State egDivider: DividerTmp = new DividerTmp(1, 60, 10, '#ffe9f0f0');

// ···

  build() {
    // ···
          List(
            // ···
          ) {
            // ···
          }
          .divider(this.egDivider)
        // ···
  }
}
```

This example draws a divider with a thickness of 1 vp from 60 vp away from the start edge of the list to 10 vp away from the end edge, which achieves the divider style of the settings list shown in Figure 13.

1. The divider width creates a certain gap between **ListItem** components. When the content spacing set for **List** is smaller than the divider width, the gap between **ListItem** components uses the divider width.
2. When **List** has multiple columns, the startMargin and endMargin of the divider apply to each column.
3. The divider of the **List** component is drawn between two **ListItem** components. No divider is drawn above the first **ListItem** or below the last **ListItem**.

#### Adding a Scrollbar

When the total height (width) of list items exceeds the screen height (width), the list can scroll vertically (horizontally). The scrollbar of a list enables users to quickly navigate the list content, as shown below.

**Figure 14** Scrollbar of a list

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/9v00ZQtYQfS0zH9kA6o3lA/en-us_image_0000002828548971.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=908774B858625B83B003560AE87B669462BB5E86A824C7DE45A47FCE8627124C)

When using the **List** component, you can use the **scrollBar** attribute to control the display of the list scrollbar. The value type of **scrollBar** is [BarState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#barstate). When the value is **BarState.Auto**, the scrollbar is displayed as required: It is displayed when the scrollbar area is touched and becomes thicker when being dragged; it automatically disappears after 2 seconds of inactivity.

The default value of the **scrollBar attribute** is **BarState.Off** in API version 9 and earlier versions and **BarState.Auto** since API version 10.

```
List(
  // ···
) {
  // ···
}
// ···
.scrollBar(BarState.Auto)
```

#### Adding an External Scrollbar

To add an external scrollbar to a [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component, you can use the [ScrollBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-scrollbar) component. By binding both the **List** and **ScrollBar** components to the same [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) object, you can ensure they stay synchronized.

1. Create a [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) object named **listScroller**.
  ```
  private listScroller: Scroller = new Scroller();
  ```
2. Bind the **listScroller** object to the **List** component using the [scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#listoptions18) parameter.
  ```
  // Use listScroller to initialize the scroller parameter to bind it with the List component.
  List({ scroller: this.listScroller }) {
  // ···
  }
  ```
3. Bind the **listScroller** object to the **ScrollBar** component using the [scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-scrollbar#scrollbaroptions) parameter.
  ```
  // Use listScroller to initialize the scroller parameter to bind it with the ScrollBar component.
  ScrollBar({ scroller: this.listScroller})
  ```

**Figure 15** External scrollbar of the List component

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/39Y5M247S7eqhFJCe-KG4A/en-us_image_0000002828668897.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBA015A1563D886BF802E250AF9E25D895DA6A6E4E070C715AD5C935FEB8C245)

- The ScrollBar component can also be used with other scrollable components such as ArcList, Grid, Scroll, and WaterFlow.
- On devices with circular screens, you can use the List component with the ArcScrollBar component to add an arc scrollbar to your list layout. For details, see Adding an External Scrollbar: ArcScrollBar.

#### Adding Grouping Support

By allowing data to be displayed in groups in the list, you make the list easier to scan and navigate. Grouping is common in real-world applications. For example, the contacts list below use grouping.

**Figure 16** Contacts list with grouping

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/lRHjV6a1QGSxKy7m3n7shg/en-us_image_0000002800269016.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5993B64A6DE1B451DD436A3DAB242B6F4C934FC9A46D0BAA9AB95C1374BBFBA)

You can use **ListItemGroup** to group items in the **List** component to build a two-dimensional list.

A **List** component allows one or more **ListItemGroup** child components. By default, the width of **ListItemGroup** is equal to that of **List**. When initializing **ListItemGroup**, you can use the **header** parameter to set its header.

```
@Entry
@Component
export struct GroupedList {
  @Builder
  itemHead(text: string) {
    // Header of the list group, corresponding to the group A and B locations.
    Text(text)
      .fontSize(20)
      .backgroundColor('#fff1f3f5')
      .width('100%')
      .padding(5)
  }

  build() {
    // ···
          List(
            // ···
          ) {
            ListItemGroup({ header: this.itemHead('A') }) {
              // Render the repeated list items of group A.
            // ···
            }

            ListItemGroup({ header: this.itemHead('B') }) {
              // Render the repeated list items of group B.
            // ···
            }
          }
        // ···
  }
}
```

If the structures of multiple **ListItemGroup** components are similar, you can combine the data of these components into an array and use **ForEach** to render them cyclically. For example, in the contacts list, the **contacts** data of each group (for details, see [Iterating List Content](#iterating-list-content)) and the **title** data of the corresponding group are combined and defined as the **contactsGroups** array. Then, with rendering of **contactsGroups** in **ForEach**, a contact list with multiple groups is implemented. For details, see the example in [Adding a Sticky Header](#adding-a-sticky-header).

#### Adding a Sticky Header

The sticky header is a common pattern for keeping the header in the same place on the screen while the user scrolls down the list. As shown in the following figure, when you scroll through group A in the contacts list, the header of group B is always below group A. When you start scrolling through group B, the header of group B is fixed at the top of the screen. After group B has been scrolled to the bottom, the header of group B is replaced by the header of next group.

Sticky headers not only signify the representation and usage of data in the respective groups, but also help users navigate through a large amount of information, thereby avoiding unnecessary scrolling between the top of the area where the header is located and the area of interest.

**Figure 17** Sticky header

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/m2-vplDqRtm_G1fiOwz50g/en-us_image_0000002800109076.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=936E746794DAC29F39258387A49CD03E434F6824055CFF7616A4C7E4577A9A1F)

You can set a sticky header or footer for a **ListItemGroup** component by setting the [sticky](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#sticky9) attribute of its parent **List** component.

Setting the **sticky** attribute to **StickyStyle.Header** implements a sticky header. To implement a sticky footer, use the **footer** parameter to initialize the footer of **ListItemGroup** and set the **sticky** attribute to **StickyStyle.Footer**.

```
import { util } from '@kit.ArkTS';

class Contact {
  public key: string = util.generateRandomUUID(true);
  public name: string | Resource;
  public icon: Resource;

  constructor(name: string | Resource, icon: Resource) {
    this.name = name;
    this.icon = icon;
  }
}

class ContactsGroup {
  public title: string = '';
  public contacts: Array<object> | null = null;
  public key: string = '';
}

export class ContactsGroupDataSource implements IDataSource {
  private list: object[] = [];

  constructor(list: object[]) {
    this.list = list;
  }

  totalCount(): number {
    return this.list.length;
  }

  getData(index: number): object {
    return this.list[index];
  }

  // Register the data change listener to notify LazyForEach to refresh when the data source changes. In this example, the data source is static and does not change, so no listener needs to be registered and this is an empty implementation.
  registerDataChangeListener(listener: DataChangeListener): void {
  }

  // Unregister the data change listener. In this example, the data source is static and no data change listener is registered, so there is nothing to unregister and this is an empty implementation.
  unregisterDataChangeListener(listener: DataChangeListener): void {
  }
}

export let contactsGroups: object[] = [
  {
    title: 'A',
    contacts: [
      // The value in the app.string.contacts_A_one resource file is 'Alice', and app.media.iconA is a custom resource.
      new Contact($r('app.string.contacts_A_one'), $r('app.media.iconA')),
      // The value in the app.string.contacts_A_two resource file is 'Ann', and app.media.iconB is a custom resource.
      new Contact($r('app.string.contacts_A_two'), $r('app.media.iconB')),
      // app.media.iconC is a custom resource.
      new Contact('Angela', $r('app.media.iconC')),
    ],
    key: util.generateRandomUUID(true)
  } as ContactsGroup,
  {
    title: 'B',
    contacts: [
      // The value in the app.string.contacts_B_one resource file is 'Ben', and app.media.iconD is a custom resource.
      new Contact($r('app.string.contacts_B_one'), $r('app.media.iconD')),
      // The value in the app.string.contacts_B_three resource file is 'Bryan', and app.media.iconE is a custom resource.
      new Contact($r('app.string.contacts_B_three'), $r('app.media.iconE'))
    ],
    key: util.generateRandomUUID(true)
  } as ContactsGroup
];
export let contactsGroupsDataSource: ContactsGroupDataSource = new ContactsGroupDataSource(contactsGroups);

@Entry
@Component
export struct StickyHeaderList {
  // Define the contactsGroups array.
  @Builder
  itemHead(text: string) {
    // Header of the list group, corresponding to the group A and B locations.
    Text(text)
      .fontSize(20)
      .backgroundColor('#fff1f3f5')
      .width('100%')
      .padding(5)
  }

  build() {
    // ...
          List() {
            // Lazy-load the ListItemGroup components. contactsGroups is the data set of contacts and titles of multiple groups.
            LazyForEach(contactsGroupsDataSource, (itemGroup: ContactsGroup) => {
              ListItemGroup({ header: this.itemHead(itemGroup.title) }) {
                // Render ListItem components cyclically.
                if (itemGroup.contacts) {
                  LazyForEach(new ContactsGroupDataSource(itemGroup.contacts), (item: Contact) => {
                    ListItem() {
                      Row() {
                        Image(item.icon).width(40).height(40).margin(10)
                        Text(item.name).fontSize(20)
                      }.width('100%').justifyContent(FlexAlign.Start)
                    }
                  }, (item: Contact) => JSON.stringify(item))
                }
              }
            }, (itemGroup: ContactsGroup) => JSON.stringify(itemGroup))
          }
          .sticky(StickyStyle.Header) // Set a sticky title.
          // ...
  }
}
```

#### Controlling the Scroll Position

In some cases you may want to control the scroll position of a list. For example, when there are a huge number of items in the news page list, you may want to allow users to quickly jump to the top or bottom of the list after they have scrolled to a certain point. Below is an example.

**Figure 18** Returning to the top of the list

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/3r4FPhrbTX2UNKq8WGXIiw/en-us_image_0000002828548973.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF3C7E724C883100C2FA6C4E6FEEDCBAD174D879A1A4CC20F09771D5FBD6E7A9)

When the **List** component is initialized, you can use the **scroller** parameter to bind a [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) object to control the scrolling of the list. In this example of a news page list, the **scrollToIndex** API of the **Scroller** object is used to scroll the list to the list item with the specified index. This allows the user to return to the top of the list by clicking a specific button.

To start with, create a **Scroller** object **listScroller**.

```
private listScroller: Scroller = new Scroller();
```

Then, use **listScroller** to initialize the **scroller** parameter to bind it with the **List** component. Set **scrollToIndex** to **0**, meaning to return to the top of the list.

```
Stack({ alignContent: Alignment.Bottom }) {
  // Use listScroller to initialize the scroller parameter to bind it with the List component.
  List({ space: 20, scroller: this.listScroller }) {
    // ...
  }

  Button() {
    // ...
  }
  // ...
  .onClick(() => {
    // Specify where e to jump when the specific button is clicked, which is the top of the list in this example.
    this.listScroller.scrollToIndex(0);
  })
}
```

#### Handling Scroll Position Changes

Many applications need to listen for and respond to changes in list scroll positions. For example, with regard to a contacts list, if scrolling spans more than one group, the alphabetical index bar at one side of the list also needs to be updated to highlight the letter corresponding to the current group.

Another common example is a scrolling list working with a multi-level index bar, as in the case of a product category page in a shopping application.

**Figure 19** Alphabetical index bar's response to contacts list scrolling

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/urZzpBvhQ2uYq3SUfVurNQ/en-us_image_0000002828668899.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A0671312F2C5A7289D463CD33F7EF2C1B90FE9C4B5E080AEE90B4C1C410C16D)

As shown above, when the contacts list scrolls from group A to B, the alphabetical index bar on the right also changes from A to B. This behavior can be implemented by listening for the [onScrollIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#onscrollindex) event of the **List** component. The alphabetical index bar is implemented using the [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer) component.

When the list scrolls, the **selectedIndex** value of the letter to highlight in the alphabet index bar is recalculated based on the **firstIndex** value of the item to which the list has scrolled. In the **AlphabetIndexer** component, the index of the highlighted item is set through the **selected** attribute. When the value of **selectedIndex** changes, the **AlphabetIndexer** component is re-rendered to highlight the corresponding letter.

```
const alphabets = ['#', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K',
  'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'];

// ...

@Entry
@Component
export struct ResponsiveScrollPositionList {
  @State selectedIndex: number = 0;
  private listScroller: Scroller = new Scroller();
  // ...

  build() {
    // ...
          Stack({ alignContent: Alignment.End }) {
            // Use the List component to handle scroll position changes.
            // Use listScroller to initialize the scroller parameter to bind it with the List component.
            List({ scroller: this.listScroller }) {
              // ...
            }
            .onScrollIndex((firstIndex: number) => {
              // Recalculate the value of this.selectedIndex in the alphabetical index bar based on the index of the item to which the list has scrolled.
              // ...
            })

            // AlphabetIndexer component
            AlphabetIndexer({ arrayValue: alphabets, selected: 0 })
              .selected(this.selectedIndex)
              .onSelect((index: number) => {
                this.listScroller.scrollToIndex(index);
              })
          }
          // ...
  }
}
```

During index calculation, each **ListItemGroup** component is taken as a whole and assigned an index, and the indexes of the list items within are not included in the calculation.

#### Responding to Swipe on List Items

Swipe menus are common in many applications. For example, a messaging application generally provides a swipe-to-delete feature for its message list. This feature allows users to delete a message by swiping left on it and touching the delete button, as shown in the following figure. For details about how to add a badge to the profile picture of a list item, see [Adding a Badge to a List Item](#adding-a-badge-to-a-list-item).

**Figure 20** Swipe-to-delete feature

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/AnW_l2O5T6GxQBMk_hyRCw/en-us_image_0000002800269018.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5C1EC015835CDF9F347D4ED21E39841371B90A803ED87F0BBAF5F4672B3C3F5)

Swiping left or right on a list item can be implemented through the [swipeAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem#swipeaction9) attribute of **ListItem**. In initialization of the **swipeAction** attribute, the **SwipeActionOptions** parameter is mandatory, wherein the **start** parameter indicates the component that appears from the start edge when the list item is swiped right, and the **end** parameter indicates the component that appears from the end edge when the list item is swiped left.

In a message list, the **end** parameter specifies the custom component (that is, a delete button) that slides out from the trailing end when a **ListItem** is swiped left. In initialization of the **end** attribute, the index of the sliding list item is passed to the delete button. When the user touches the delete button, the data corresponding to the list item is deleted based on the index.

1. Build the component that appears from the end edge when the list item is swiped left.
  ```
  @Builder
  itemEnd(index: number) {
    // Build the component that appears from the end edge when the list item is swiped left.
    Button({ type: ButtonType.Circle }) {
      Image($r('sys.media.ohos_ic_bottomsheet_close'))
        .width(40)
        .height(40)
    }
    // ...
    .onClick(() => {
      // this.arr is the list data source, which can be constructed as required. A specified data item can be deleted from the data source upon click.
      this.arr.splice(index, 1);
    })
  }
  ```
2. Binds the **swipeAction** attribute to a list item that can be swiped left.
  ```
  // When constructing a list, use ForEach to render list items based on the data source this.messages.
  ListItem() {
    // ···
  }.swipeAction({
    end: {
      // index is the index of the list item.
      builder: () => {
        // ···
        this.itemEnd(this.index);
      },
    }
  }) // Set the swipe action.
  ```

#### Adding a Badge to a List Item

A badge is an intuitive, unobtrusive visual indicator to draw attention and convey a specific message. For example, a badge can be displayed in the upper right corner of the message list to indicate that there are new messages, as shown in the following figure.

**Figure 21** Adding a badge to a list item

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/1L6AOLwrSvCODpijw5CkQg/en-us_image_0000002800109078.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3C3B73525719A77B775DF3DCBAD593EDB7FAC5609FF16859D0B7A27A904FB9F)

To add a badge, use the [Badge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-badge) component in **ListItem**. The **Badge** component is a container that can be attached to another component for tagging.

In a message list, if you want to display a badge in the upper right corner of a message, wrap the corresponding component inside the **Badge** component within the list item.

In the **Badge** component, the **count** and **position** parameters are used to set the number of notifications and the position to display the badge, respectively. You can also use the **style** parameter to spruce up the badge.

```
ListItem() {
  // Add a badge to the upper right corner of the message item.
  Badge({
    count: 1,
    position: BadgePosition.RightTop,
    style: { badgeSize: 16, badgeColor: '#FA2A2D' }
  }) {
    // ...
  }
}
```

#### Implementing Pull-Down-to-Refresh and Pull-Up-to-Load

The pull-down-to-refresh and pull-up-to-load features are widely used in mobile applications, such as news applications. In effect, the implementation of these two features follows the same process: (1) As response to a [touch event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch), a refresh or load view is displayed at the top or bottom of the page; (2) when the refresh or load is complete, the refresh or load view is hidden.

The following describes the implementation of the pull-and-refresh feature:

1. Listen for the finger press event and record the value of the initial position.
2. Listen for the finger movement event, and record and calculate the difference between the value of the current position and the initial value. If the difference is greater than 0, the finger moves downward. Set the maximum value for the movement.
3. Listen for the finger lift event. If the movement reaches the maximum value, trigger data loading and display the refresh view. After the loading is complete, hide the view.

To implement the pull-down-to-refresh feature, you are advised to use the [Refresh](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-refresh) component.

For details about how to implement pull-down refresh and pull-up loading, see [News Data Loading](https://developer.huawei.com/consumer/en/codelabsPortal/carddetails/tutorials_NEXT-NewsDataArkTS).

#### Editing a List

The list editing mode is frequently used in various scenarios, such as to-do list management, file management, and note management. In editing mode, adding and deleting list items are the most basic functions. The core is to add and delete data in the data set corresponding to the list items.

The following uses to-do list management as an example to describe how to quickly add and delete list items.

#### Adding a List Item

As shown below, when a user touches **Add**, a page is displayed for the user to set options for the new list item. After the user touches **OK**, the corresponding item is added to the list.

**Figure 22** Adding a to-do task

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/475S3nYtTAiwKvIQa5_c1g/en-us_image_0000002828548975.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=F30DCE3782D08E1CB7EC6F346BD3D6EEC86DFD1D43AF8029A0750A35EEA75F8F)

The process of implementing the addition feature is as follows:

1. Define the list item data structure. In this example, a to-do data structure is defined.
  ```
  // ToDo.ets
  import { util } from '@kit.ArkTS';
  
  export class ToDo {
    public key: string = util.generateRandomUUID(true);
    public name: string;
  
    constructor(name: string) {
      this.name = name;
    }
  }
  ```
2. Build the overall list layout and list items.
  ```
  import { ToDo } from './ToDo';
  
  @Component
  export struct ToDoListItem {
    @Link isEditMode: boolean;
    @Link selectedItems: ToDo[];
    private toDoItem: ToDo = new ToDo('');
  
    build() {
      Flex({ justifyContent: FlexAlign.SpaceBetween, alignItems: ItemAlign.Center }) {
      // ···
      }
      // ···
      .width('100%')
      .height(80)
      // .padding(): Set this parameter based on the use case.
      .borderRadius(24)
      // .linearGradient(): Set this parameter based on the use case.
      .gesture(
        GestureGroup(GestureMode.Exclusive,
          LongPressGesture()
            .onAction(() => {
            })
        )
      )
    }
  }
  ```
3. Initialize the to-do list data and available items, and build the list layout and list items.
  ```
  import { ToDo } from './ToDo';
  import { ToDoListItem } from './ToDoListItem';
  
  @Entry
  @Component
  export struct AddListItem {
    @State toDoData: ToDo[] = [];
    @Watch('onEditModeChange') @State isEditMode: boolean = false;
    @State selectedItems: ToDo[] = [];
    private availableThings: string [] = [];
  
    aboutToAppear(): void {
      const context = this.getUIContext().getHostContext() as common.UIAbilityContext;
      try {
        const reading = context.resourceManager.getStringByNameSync('Reading')
        this.availableThings.push(reading)
      } catch (e) {
        hilog.error(0x0000, 'testTag', 'Failed to get Reading: %{public}s', JSON.stringify(e) ?? '');
      }
      try {
        const exercise = context.resourceManager.getStringByNameSync('Exercise')
        this.availableThings.push(exercise)
      } catch (e) {
        hilog.error(0x0000, 'testTag', 'Failed to get Exercise: %{public}s', JSON.stringify(e) ?? '');
      }
      try {
        const travel = context.resourceManager.getStringByNameSync('Travel')
        this.availableThings.push(travel)
      } catch (e) {
        hilog.error(0x0000, 'testTag', 'Failed to get Travel: %{public}s', JSON.stringify(e) ?? '');
      }
      try {
        const listening = context.resourceManager.getStringByNameSync('Listening_Music')
        this.availableThings.push(listening)
      } catch (e) {
        hilog.error(0x0000, 'testTag', 'Failed to get Listening_Music: %{public}s', JSON.stringify(e) ?? '');
      }
      try {
        const watching = context.resourceManager.getStringByNameSync('Watching_Films')
        this.availableThings.push(watching)
      } catch (e) {
        hilog.error(0x0000, 'testTag', 'Failed to get Watching_Films: %{public}s', JSON.stringify(e) ?? '');
      }
      try {
        const singing = context.resourceManager.getStringByNameSync('Singing')
        this.availableThings.push(singing)
      } catch (e) {
        hilog.error(0x0000, 'testTag', 'Failed to get Singing: %{public}s', JSON.stringify(e) ?? '');
      }
    }
  
    onEditModeChange() {
      if (!this.isEditMode) {
        this.selectedItems = [];
      }
    }
  
    build() {
      // ...
        Column(
          // ...
        ) {
          // ...
              Row() {
                if (this.isEditMode) {
                  Text('X')
                    .fontSize(20)
                    .onClick(() => {
                      this.isEditMode = false;
                    })
                    .margin({ left: 20, right: 20 })
                } else {
                  // The value in the app.string.TodoItem resource file is 'To-Do.'
                  Text($r('app.string.TodoItem'))
                    .fontSize(36)
                    .margin({ left: 40 })
                  Blank()
                  Text('+')// Provide an entry for adding a list item, that is, add a click event for the add button.
                  // ...
                    .onClick(() => {
                      this.getUIContext().showTextPickerDialog({
                        range: this.availableThings,
                        onAccept: (value: TextPickerResult) => {
                          let arr = Array.isArray(value.index) ? value.index : [value.index];
                          for (let i = 0; i < arr.length; i++) {
                            this.toDoData.push(new ToDo(this.availableThings[arr[i]])); // Add to-do list items (available items).
                          }
                        },
                      })
                    })
                }
                // ...
  
              List({ space: 10 }) {
                ForEach(this.toDoData, (toDoItem: ToDo) => {
                  ListItem() {
                    // Place each item of toDoData into the list item in the form of model.
                    ToDoListItem({
                      isEditMode: this.isEditMode,
                      toDoItem: toDoItem,
                      selectedItems: this.selectedItems
                    })
                  }
                }, (toDoItem: ToDo) => toDoItem.name.toString())
              }
            }
          }
          // ...
    }
  }
  ```

#### Deleting a List Item

As shown below, when the user long presses a list item to enter the deletion mode, a page is displayed for the user to delete the list item. After the user selects the list item and touches the delete button, the list item is deleted.

**Figure 23** Deleting a to-do task

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/uLapX5phR-S8OsGWIGARQw/en-us_image_0000002828668901.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B69CE374EF0B3C17F090AA2E5ADA946C74BD126294469D4EC3F97505B9D9D03A)

The process of implementing the deletion feature is as follows:

1. Generally, the deletion feature is available only after the list enters the editing mode. Therefore, the entry to the editing mode needs to be provided.
  In this example, by listening for the long press event of a list item, the list enters the editing mode when the user long presses a list item.
  ```
  import { util } from '@kit.ArkTS';
  
  // Structure reference
  export class ToDo {
    public key: string = util.generateRandomUUID(true);
    public name: string;
    public toDoData: ToDo[] = [];
  
    constructor(name: string) {
      this.name = name;
    }
  }
  ```
  Refer to the code snippet below:
  ```
  Flex({ justifyContent: FlexAlign.SpaceBetween, alignItems: ItemAlign.Center }) {
    // ...
  }
  // ...
  .gesture(
    GestureGroup(GestureMode.Exclusive,
      LongPressGesture()
        .onAction(() => {
          if (!this.isEditMode) {
            this.isEditMode = true; // Enter the editing mode.
          }
        })
    )
  )
  ```
2. Respond to the user's selection and record the list items to be deleted.
  In this to-do list example, the list items are selected or unselected according to the user's selection.
  ```
  import { util } from '@kit.ArkTS';
  
  // Structure reference
  export class ToDo {
    public key: string = util.generateRandomUUID(true);
    public name: string;
    public toDoData: ToDo[] = [];
  
    constructor(name: string) {
      this.name = name;
    }
  }
  ```
  Refer to the code snippet below:
  ```
  if (this.isEditMode) {
    Checkbox()
      .onChange((isSelected) => {
        if (isSelected) {
          this.selectedItems.push(new ToDo(this.toDoItem.name)); // When an item is selected, it is added to the selectedItems array. Make adjustment based on actual scenarios.
        } else {
          let index = this.selectedItems.findIndex(selectedItem => selectedItem.name === this.toDoItem.name);
          if (index !== -1) {
            this.selectedItems.splice(index, 1); // When an item is deselected, it is deleted from the selectedItems array.
          }
        }
      })
  }
  ```
3. Respond to the user's clicking the delete button and delete the corresponding items from the list.
  ```
  import { util } from '@kit.ArkTS';
  
  // Structure reference
  export class ToDo {
    public key: string = util.generateRandomUUID(true);
    public name: string;
    public toDoData: ToDo[] = [];
  
    constructor(name: string) {
      this.name = name;
    }
  }
  ```
  Refer to the code snippet below:
  ```
  // The value in the app.string.delete resource file is 'Delete.'
  Button($r('app.string.delete'))
  // ···
    .onClick(() => {
      // this.toDoData is the to-do list item, which can be constructed based on service requirements. After an item is clicked, the corresponding data is removed.
      this.toDoData = this.toDoData.filter(toDoItem =>
      !this.selectedItems.some(selectedItem => selectedItem.name === toDoItem.name));
      this.isEditMode = false;
    })
  ```

#### Handling a Long List

While [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach) is suitable for short lists, using it for long lists with a large number of items can significantly slow down page loading, as it loads all items at once. Therefore, for better list performance, use [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach) instead to implement on-demand iterative data loading.

For details about the implementation, see the example in [LazyForEach: Lazy Data Loading](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach).

When the list is rendered in lazy loading mode, to improve the list scrolling experience and minimize white blocks during list scrolling, you can use the **cachedCount** parameter of the **List** component to set the number of cached list items. With lazy loading, only content outside the visible area up to the [cachedCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#cachedcount) limit will be preloaded, whereas non-lazy loading will load all content. For both lazy and non-lazy loading, only the items within the visible area plus the **cachedCount**-specified number of items outside the visible area are laid out.

```
List(
// ···
) {
// ···
}.cachedCount(3)
```

The following uses a vertical list as an example:

- When **cachedCount** is set for the list, the system preloads and lays out the **cachedCount**-specified number of rows of list items both above and below the currently visible area of the list. When calculating the number of rows for list items, the system takes into account the number of rows from the list items within a list item group. If a list item group does not contain any list items, then the entire list item group is counted as one row.
- When a list is nested with **LazyForEach**, and within **LazyForEach** there is a list item group, **LazyForEach** will create **cachedCount**-specified number of list item groups both above and below the currently visible area of the list.

1. A greater **cachedCount** value may result in higher CPU and memory overhead of the UI. Adjust the value by taking into account both the comprehensive performance and user experience.
2. When a list uses data lazy loading, all list items except the list items in the display area and the cached list items are destroyed.

#### Collapsing and Expanding

The collapsing and expanding of list items are widely used, often applied in scenarios such as displaying information lists and filling out forms.

**Figure 24** Collapsing and expanding of list items

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/THMrxPzDQouMEql2_8vTqw/en-us_image_0000002800269020.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2826E686CBCF512821C612B9909A72C26B8854BD442DBC3D740170C8B680375)

The process of implementing the collapsing and expanding effect of list items is as follows:

1. Define the list item data structure.
  ```
  import { curves } from '@kit.ArkUI';
  
  interface ItemInfo {
    index: number,
    name: ResourceStr,
    label: ResourceStr,
    type?: string,
  }
  
  interface ItemGroupInfo extends ItemInfo {
    children: ItemInfo[]
  }
  ```
2. Construct a list structure.
  ```
    @State routes: ItemGroupInfo[] = [
      {
        index: 0,
        name: 'basicInfo',
        // The value in the app.string.Personal_Basic_Information resource file is 'Basic personal information.'
        label: $r('app.string.Personal_Basic_Information'),
        children: [
          {
            index: 0,
            // The value in the app.string.nick_name resource file is 'Nickname.'
            name: $r('app.string.nick_name'),
            label: 'xxxx',
            type: 'Text'
          },
          {
            index: 1,
            // The value in the app.string.avatar resource file is 'Profile picture.'
            name: $r('app.string.avatar'),
            label: $r('sys.media.ohos_user_auth_icon_face'),
            type: 'Image'
          },
          {
            index: 2,
            // The value in the app.string.age resource file is 'Age.'
            name: $r('app.string.age'),
            label: 'xxxx',
            type: 'Text'
          },
          {
            index: 3,
            // The value in the app.string.birthday resource file is 'Gender.'
            name: $r('app.string.birthday'),
            label: 'xxxxxxxxx',
            type: 'Text'
          },
          {
            index: 4,
            // The value in the app.string.gender resource file is 'Gender'.
            name: $r('app.string.gender'),
            label: 'xxxxxxxx',
            type: 'Text'
          },
        ]
      },
      {
        index: 1,
        name: 'equipInfo',
        // The value in the app.string.Device_Information resource file is "Device information."
        label: $r('app.string.Device_Information'),
        children: []
      },
      {
        index: 2,
        name: 'appInfo',
        // The value in the app.string.Application_usage_information resource file is 'App usage.'
        label: $r('app.string.Application_usage_information'),
        children: []
      },
      {
        index: 3,
        name: 'uploadInfo',
        // The value in the app.string.data_you_voluntarily_uploaded resource file is 'Data you actively upload.'
        label: $r('app.string.data_you_voluntarily_uploaded'),
        children: []
      },
      {
        index: 4,
        name: 'tradeInfo',
        // The value in the app.string.Trading_and_asset_information resource file is 'Transactions & assets.'
        label: $r('app.string.Trading_and_asset_information'),
        children: []
      },
      {
        index: 5,
        name: 'otherInfo',
        // The value in the app.string.Other_materials resource file is 'Other materials.'
        label: $r('app.string.Other_materials'),
        children: []
      },
    ];
    @State expandedItems: boolean[] = Array(this.routes.length).fill(false);
    @State selection: string | null = null;
  
    // ...
  
    build() {
      // ...
            Column() {
              List({ space: 10 }) {
                ForEach(this.routes, (itemGroup: ItemGroupInfo) => {
                  ListItemGroup({
                    header: this.ListItemGroupHeader(itemGroup),
                    style: ListItemGroupStyle.CARD,
                  }) {
                    if (this.expandedItems[itemGroup.index] && itemGroup.children) {
                      ForEach(itemGroup.children, (item: ItemInfo) => {
                        ListItem({ style: ListItemStyle.CARD }) {
                          Row() {
                            Text(item.name)
                            Blank()
                            if (item.type === 'Image') {
                              Image(item.label)
                                .height(20)
                                .width(20)
                            } else {
                              Text(item.label)
                            }
                            Image($r('sys.media.ohos_ic_public_arrow_right'))
                              .fillColor($r('sys.color.ohos_id_color_fourth'))
                              .height(30)
                              .width(30)
                          }
                          .width('100%')
                        }
                        .width('100%')
                        .animation({ curve: curves.interpolatingSpring(0, 1, 528, 39) })
                      })
                    }
                  }.clip(true)
                })
              }
              .width('100%')
            }
            .width('100%')
            .height('100%')
            .justifyContent(FlexAlign.Start)
            .backgroundColor($r('sys.color.ohos_id_color_sub_background'))
            // ...
    }
  }
  ```
3. Control list item expansion by changing the state of **ListItem** components, and implement expand/collapse animations through [animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-animatorproperty#animation) and [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#animateto).
  ```
  @Builder
  ListItemGroupHeader(itemGroup: ItemGroupInfo) {
    Row() {
      Text(itemGroup.label)
      Blank()
      Image($r('sys.media.ohos_ic_public_arrow_down'))
        .fillColor($r('sys.color.ohos_id_color_fourth'))
        .height(30)
        .width(30)
        .rotate({ angle: !!itemGroup.children.length ? (this.expandedItems[itemGroup.index] ? 180 : 0) : 180 })
        .animation({ curve: curves.interpolatingSpring(0, 1, 228, 22) })
    }
    .width('100%')
    .padding(10)
    .animation({ curve: curves.interpolatingSpring(0, 1, 528, 39) })
    .onClick(() => {
      if (itemGroup.children.length) {
        this.getUIContext()?.animateTo({ curve: curves.interpolatingSpring(0, 1, 528, 39) }, () => {
          this.expandedItems[itemGroup.index] = !this.expandedItems[itemGroup.index];
        })
      }
    })
  }
  ```

#### Switching the Layout Direction

In certain scenarios, you may want a list to automatically scroll upward when new data is inserted at the bottom of the list to reveal the newly added items. Typical use cases include live-stream comments and instant messaging applications. By default, when the **List** component is using its normal layout, appending items to the bottom maintains the current content position without automatic scrolling. This behavior can be modified by switching the layout direction to achieve the desired effect.

**Figure 25** Real-time message scrolling

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/S0Qg8yiGTSW-ZhmYi94asg/en-us_image_0000002800109080.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B275FA0073EBEA285F22B17CAD918B4E580487F8247DDE9127352305E8518D9)

1. Define the list item data structure.
  ```
  interface Message {
    id: number
    content: ResourceStr
    sender: ResourceStr
  }
  ```
2. Construct a list structure and set [stackFromEnd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#stackfromend19) to **true**. This configuration causes the list to automatically scroll upward when new items are inserted at the bottom.
  ```
  @State messages: Message[] = [];
  
  aboutToAppear(): void {
    const context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    let welcomeLiveRoom = '';
    let system = '';
    let helloEveryone = '';
    let anchors = '';
    try {
      welcomeLiveRoom = context.resourceManager.getStringByNameSync('welcome_live_room');
    } catch (e) {
      hilog.error(0x0000, 'testTag', 'Failed to get welcome_live_room: %{public}s', JSON.stringify(e) ?? '');
    }
    try {
      system = context.resourceManager.getStringByNameSync('system');
    } catch (e) {
      hilog.error(0x0000, 'testTag', 'Failed to get system: %{public}s', JSON.stringify(e) ?? '');
    }
    try {
      helloEveryone = context.resourceManager.getStringByNameSync('hello_everyone');
    } catch (e) {
      hilog.error(0x0000, 'testTag', 'Failed to get hello_everyone: %{public}s', JSON.stringify(e) ?? '');
    }
    try {
      anchors = context.resourceManager.getStringByNameSync('anchors');
    } catch (e) {
      hilog.error(0x0000, 'testTag', 'Failed to get anchors: %{public}s', JSON.stringify(e) ?? '');
    }
    this.messages = [
      { id: 1, content: welcomeLiveRoom, sender: system },
      { id: 2, content: helloEveryone, sender: anchors }
    ];
  }
  
  build() {
    // ...
          Column() {
            // Chat message area.
            List({ space: 10 }) {
              ForEach(this.messages, (item: Message) => {
                ListItem() {
                  this.MessageItem(item)
                }
              }, (item: Message) => item.id.toString())
            }
            .stackFromEnd(true)
            .layoutWeight(1) // Occupy the remaining space.
            .alignListItem(ListItemAlign.Center)
  
            // ...
          }
          .width('100%')
          .height('100%')
          // ...
  }
  ```

#### Handling Swipe Release Events

Since API version 20, scrollable components ([Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid), [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll), and [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow)) support swipe release event callbacks. These callbacks are triggered when the user lifts their finger from the screen, reporting the instantaneous swipe velocity. You can use the callbacks to implement custom scroll positioning effects, such as snap scrolling for short news items and free scrolling for long articles.

**Figure 26** Custom scroll positioning effects

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/4kiHtcpnRWmgePqe0O6uIA/en-us_image_0000002828548977.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C8EF7F6AD602F2D13186977734EAE9ACA4CA08B4019FF57CFA6B0E40BD0225F)

1. Define the news item data structure.
  ```
  class News {
    public id: string;
    public title: ResourceStr;
    public content: ResourceStr;
    public type: string;
  
    constructor(id: string, title: ResourceStr, content: ResourceStr, type: string) {
      this.id = id;
      this.title = title;
      this.content = content;
      this.type = type;
    }
  }
  ```
2. Construct news data, using **type** to distinguish between news item types.
  ```
  @State newsData: Array<News> = [
    // The value in the app.string.new_title resource file is 'Headline.'
    // The value in the app.string.new_short resource file is 'Short news content for quick browsing.'
    new News('1', $r('app.string.new_title'), $r('app.string.new_short'), 'short'),
    new News('2', $r('app.string.new_title'), $r('app.string.new_short'), 'short'),
    // The value in the app.string.new_long resource file is 'Long news content for full browsing.'
    new News('3', $r('app.string.new_title'), $r('app.string.new_long'), 'long'),
    new News('4', $r('app.string.new_title'), $r('app.string.new_short'), 'short'),
    new News('5', $r('app.string.new_title'), $r('app.string.new_long'), 'long'),
  ];
  ```
3. Implement the swipe release event handling (**onWillStopDragging**) and news processing logic:
  - The **onWillStopDragging** callback reports the instantaneous swipe velocity when the user lifts their finger, with direction detection (positive value for upward swipes, negative for downward swipes).
    ```
    .onWillStopDragging((velocity: number) => {
      if (velocity < 0) {
        // Handle downward swipes.
      } else {
        // Handle upward swipes.
      }
      // ...
    })
    ```
  - The current item's position information is obtained through the [getItemRect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#getitemrect11) API.
    ```
    let rect = this.scrollerForList.getItemRect(this.currentIndex);
    ```
  - For short news items, the list directly snaps to adjacent items.
    ```
    if (velocity > 10) {
      this.scrollerForList.scrollToIndex(this.currentIndex, true, ScrollAlign.START)
    } else if (velocity < -10) {
      this.scrollerForList.scrollToIndex(this.currentIndex + 1, true, ScrollAlign.START)
    }
    ```
  - For long news articles, the system calculates the remaining visible area to determine the optimal scroll end point.
    ```
    let rect = this.scrollerForList.getItemRect(this.currentIndex);
    if (velocity < -30) {
      if (rect) {
        // Calculate the remaining visible portion of the current item.
        let leftRect = rect.y + rect.height;
        // End point.
        let mainPosition = -velocity * DEFAULT_FRICTION / FRICTION_SCALE;
        if (leftRect + mainPosition > 0.75 * this.listHeight) {
          this.scrollerForList.scrollToIndex(this.currentIndex + 1, true, ScrollAlign.START);
          return;
        } else if (leftRect + mainPosition < 0.25 * this.listHeight) {
          this.scrollerForList.scrollToIndex(this.currentIndex, true, ScrollAlign.END,
            { extraOffset: LengthMetrics.vp(this.listHeight * 0.3) })
          return;
        }
      }
    } else if (velocity > 30) {
      let leftRect = rect?.y + rect?.height;
      let mainPosition = velocity * DEFAULT_FRICTION / FRICTION_SCALE;
      if (leftRect + mainPosition > 0.75 * this.listHeight) {
        this.scrollerForList.scrollToIndex(this.currentIndex, true, ScrollAlign.START);
        return;
      }
    }
    ```

#### Configuring the Edge Effect

The edge effect refers to the visual and interactive feedback when users scroll beyond the boundaries of a scrollable component. The **List** component supports three edge effect types via the [edgeEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#edgeeffect) attribute: spring (bounce effect), shadow, and none. For details, see [EdgeEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#edgeeffect).

When the **List** content area occupies at least one full screen, the default edge effect is spring, as shown below.

**Figure 27** Spring edge effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/gOh8tIJwTJC0igfcechFXg/en-us_image_0000002828668903.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A2755A074ADD3F93AABEBE6B262CDE1691A5F4E11E04FCAB49FF2E4B359057C)

If **.edgeEffect(EdgeEffect.None)** is used, the List component displays no edge effect, as shown below.

**Figure 28** No edge effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/4zPSlPHgRCmBp_DMyjbzLQ/en-us_image_0000002800269022.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0267E8410C903747CBD0F69F98490735C3EC45A43C9DB067705A1E815F39B3A)

Since API version 18, **List** supports configuring edge effects for individual sides. For example, **.edgeEffect(EdgeEffect.Spring, { alwaysEnabled: true, effectEdge: EffectEdge.START })** applies the spring effect only to the start edge.

**Figure 29** Single-side edge effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/4rqfRPDGSVWdR0iwnpYnrg/en-us_image_0000002800109084.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=F428C319653178879EFC8FE972A34B449D17773BEA08D05406937D9E4D33D9CB)

Note: By default, the **List** component can produce a bounce effect only when there is more than one screen of content. To produce a bounce effect when there is less than one screen of content, configure **.edgeEffect(EdgeEffect.Spring, { alwaysEnabled: true })**.

#### Multi‑Selection by Swiping

Starting from API version 26.0.0, the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component supports finger‑swipe multi‑select in edit mode. After entering edit mode, users can swipe across multiple [ListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem) components to batch select or deselect list items. The application can set whether each **ListItem** is selectable and record the selected items via callbacks. This capability is suitable for scenarios such as file management, message lists, and to-do lists that require consecutive batch selection of list items.

**Effect of selecting multiple list items by swiping**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/kEXt-5l8RxyBRXp1rJur2g/en-us_image_0000002828548979.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D69B0C34F55AE819C44C3919566B412260E253F72CE1FC8064D63DF74631B9F)

#### Setting the Edit Mode

Call [enableEditMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#enableeditmode) to set whether to enter the edit mode. When set to **true**, the **List** enters edit mode, allowing users to swipe a single finger over multiple **ListItem** components to batch select or deselect them; when set to **false**, the **List** exits edit mode. Listen for edit‑mode changes via [onEditModeChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#oneditmodechange), and synchronise changes triggered by system back, swipe‑back, or two‑finger swipe gestures to the application state.

Configure multi‑select behavior in edit mode via [editModeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#editmodeoptions23). The **editModeOptions** object provides two swipe‑related parameters: **useDefaultMultiSelectStyle** controls whether the system check box is displayed on the right side of the **ListItem** (default: **true**); **enableTwoFingerMultiSelect** controls whether users can automatically enter edit mode and perform multi‑selection by swiping with two fingers (default: **true**). If you need a custom style, set **useDefaultMultiSelectStyle** to **false**. If you want to disable the two‑finger swipe‑to‑enter‑edit‑mode behaviour, set **enableTwoFingerMultiSelect** to **false**.

```
List({ space: 10 }) {
  // ...
}
.enableEditMode(this.enableEditMode)
.onEditModeChange((enabled: boolean) => {
  this.setEditMode(enabled);
})
.editModeOptions({ useDefaultMultiSelectStyle: true, enableTwoFingerMultiSelect: true })
```

#### Custom Multi‑Select Style

If the default multi‑select style does not meet your visual requirements, you can disable the default style and draw your own checkboxes, icons, background colours, and other edit‑mode elements within the **ListItem** content.

1. In the **editModeOptions** of the **List**, set **useDefaultMultiSelectStyle** to **false** to hide the default check box on the right side of the ListItem.
2. Within the **ListItem** content, display custom selection controls (e.g., **Checkbox**, **SymbolGlyph**, or custom images) based on the current edit‑mode state.
3. The custom selection controls and the **ListItem** itself should share the same selection data. The **ListItem** must still have **selectable**, **selected**, and **onSelect** configured, so that selection states are synchronised correctly during finger‑swipe multi‑selection.
4. After disabling the default edit style, you need to use [onGestureRecognizerJudgeBegin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-blocking-enhancement#ongesturerecognizerjudgebegin) for gesture arbitration. This allows you to decide which area can be swiped for multi‑selection. Based on the edit‑mode state, gesture type, gesture tag, or touch area, return **GestureJudgeResult.REJECT or GestureJudgeResult.CONTINUE** to determine whether the current business gesture should continue participating in recognition.

```
.onGestureRecognizerJudgeBegin((event: BaseGestureEvent, current: GestureRecognizer,
  recognizers: Array<GestureRecognizer>) => {
  // ...
  // Take the swipe multi-select gesture detection area on the left side of the list with a width of 48vp as an example.
  if (current.getTag() !== 'SWIPESELECT' && this.enableEditMode && event.fingerList[0].localX < 48) {
    return GestureJudgeResult.REJECT;
  }
  return GestureJudgeResult.CONTINUE;
})
```

#### Recording List Item Selection Results

Configure [selectable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem#selectable8), [selected](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem#selected10), and [onSelect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem#onselect8) on **ListItem**. The **selectable** attribute is used to set whether a list item is selectable, and the **selected** attribute is used to set whether a list item is currently selected. During swipe multi-selection, the component triggers the **onSelect** callback. Your application can record the latest selection state for each list item inside this callback.

```
ListItem() {
  this.ItemContent(item, index)
}
.selectable(true)
.selected(this.isSelected(item.id))
.onSelect((selected: boolean) => {
  this.updateSelected(item.id, selected);
})
```

- It is recommended to use a unique identifier that does not change with the item's position (e.g., a message ID) to record selection results. Avoid relying solely on the current index, as this may cause selected items to become misaligned after dynamic insertion or deletion of data.
- If your service logic requires preserving selection results after exiting edit mode, you can save them in the onEditModeChange callback.
- When using LazyForEach, after the data source changes, you must notify the component to refresh via DataChangeListener to ensure that list item states remain consistent with the data source during swipe multi‑selection.

#### Page Jitter When Sliding Down the List

**Symptom**

In the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component, when you slide your finger from top to bottom on the list, if data is dynamically added or content is appended at the bottom of the list at this moment, the page jitters: the list content briefly jumps upward and then recovers, visually appearing as unstable flickering or jitter.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/Qfws6uTMSKyhtyZXBuNaww/en-us_image_0000002828668905.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB98ACF9717122AD017F7E3EB0C4C27B95256B8B6CD1589F7145B4346BF7B55C)

**Possible Causes**

The root cause of the jitter is that, in the reverse layout of List, the direction of the offset change caused by newly added content at the bottom conflicts with the direction of your finger's sliding. Here, the offset is the total scroll offset obtained through the [currentOffset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#currentoffset) API, which represents the displacement of the List content relative to the top of the viewport.

The List component has two layout paths:

- Forward layout: starting from the first item of the list, items are arranged downward in sequence. This path is used when you slide your finger from bottom to top. Because the layout is anchored at the top, adding content at the bottom does not change the positions of existing items, and the offset remains unchanged. Therefore, no conflict with the finger's sliding direction occurs.
- Reverse layout: starting from the last item of the list, items are arranged upward in sequence. This path is used when you slide your finger from top to bottom. In this case, the layout calculation direction of List is opposite to the forward direction: it starts from the bottom item and determines the position of each item upward in sequence.

When content is added at the bottom at this moment, the reverse layout considers that the content in the viewport should be pushed upward, meaning the offset should increase (scrolling toward the bottom). However, when you slide your finger from top to bottom, you expect the content to move downward with your finger, meaning the offset should decrease (scrolling toward the top). These two directions are exactly opposite. The offsets in the two opposite directions conflict within the same frame: the content is first pushed in one direction and then pulled back, causing visual jitter.

**Solution**

Use [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) + [LazyVGridLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-lazyvgridlayout) instead of List. The scroll model of the Scroll component is a pure displacement offset, without the branching paths of forward/reverse layout. Therefore, no directional conflict occurs when the content size changes.

```
@Entry
@Component
struct ScrollLazyDemo {
  @State items: string[] = ScrollLazyDemo.initItems()
  private timer: number = -1

  aboutToAppear() {
    this.timer = setInterval(() => {
      this.items[this.items.length - 1] += '0123456789\n'
    }, 400)
  }

  aboutToDisappear() {
    clearInterval(this.timer)
  }

  private static initItems(): string[] {
    const arr: string[] = []
    for (let i = 0; i < 50; i++) {
      arr.push(`Item ${i + 1} \n`)
    }
    return arr
  }

  build() {
    Scroll() {
      LazyVGridLayout() {
        ForEach(this.items, (item: string) => {
          Text(item)
            .width('100%')
            .padding(12)
            .backgroundColor('#fff4f4f4')
            .borderRadius(8)
            .margin({ top: 4, bottom: 4 })
        })
      }
    }
    .initialOffset({ yOffset: Infinity })
    .width('100%')
    .height('100%')
  }
}
```

#### Sample Code

- Two-Dimensional List
- Nested Scrolling of the List Component
- List Editing Effect
