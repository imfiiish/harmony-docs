---
title: "Creating a Grid (Grid/GridItem)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-grid
fileName: arkts-layout-development-create-grid
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Lists and Grids"
updated: "2026-12-02 11:50:51"
---
# Creating a Grid (Grid/GridItem)

#### Overview

The grid layout consists of cells formed by rows and columns. You can specify the cells where items are located to create various layouts. The grid layout excels at dividing a page into regions and defining the proportion of child components. It is a key adaptive layout and applies to scenarios such as photo gallery, calendar, and calculator.

ArkUI provides the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) and [GridItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-griditem) components for building grid layouts. **Grid** is a container for defining the grid layout, while **GridItem** is a child component in the container. The **Grid** component allows creation of child components using methods such as [if/else](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-ifelse), [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach), and [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach).

This topic presents key code excerpts. For complete executable code, see [Mesh Creation Code](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/ScrollableComponent/entry/src/main/ets/pages/grid).

#### Layout and Constraints

Each item in the **Grid** container corresponds to a **GridItem** component, as shown below.

**Figure 1** Relationship between Grid and GridItem components

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/iO636ZW-SS2_NEyMR9vy2A/en-us_image_0000002800269028.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=7334F56A0CFE7265D07B159C1E5DE212679333AF293C1E7BEE89BCA48B5B0D22)

The **Grid** component accepts only **GridItem** as its child.

The grid layout is a two-dimensional layout. The **Grid** component allows you to define the number of rows and columns, proportion of each row and column, number of rows or columns that child components span, and the horizontal and vertical alignment. When it has its size changed, its child components and spacing are adjusted proportionally. By leveraging these layout capabilities, you can build grid layouts of different styles, as shown below.

**Figure 2** Grid layout

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/BBB23lC5TSWSv_a1MFS27A/en-us_image_0000002828548963.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=A648DB372F7B60008C97B07BC3A48CEF42717E9D492B4B9CA484C1FBB5BDD85C)

The size of the **Grid** component follows its width and height settings (if configured) or adapts to the size of its parent component.

Depending on the settings of the quantity and proportion of rows and columns, the **Grid** component behaves as follows:

- If both the quantity and proportion are set for rows or columns, the **Grid** component displays elements only in the set number of rows or columns, and it cannot be scrolled. (This layout mode is recommended.)
- If only the quantity or proportion is set for rows or columns, the **Grid** component lays out elements in the specified direction, and it can be scrolled to display excess elements.
- If neither the quantity nor the proportion is set for rows or columns, the **Grid** component lays out elements in the layout direction. The number of rows and columns is determined by the layout direction and the width and height of the grid. Elements that exceed the range of rows and columns are not displayed, and the **Grid** component cannot be scrolled.

#### Setting the Arrangement Mode

#### Setting the Number and Proportion of Rows and Columns

You can set the number and proportion of rows and columns to determine the overall arrangement mode of the grid layout. To do so, use the [rowsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#rowstemplate) and [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#columnstemplate) attributes of the **Grid** component.

The values of **rowsTemplate** and **columnsTemplate** are a string consisting of 'number+fr' segments, separated by spaces. Wherein **fr** indicates the number of rows or columns in the grid layout, and the number in front of **fr** is used to calculate the proportion of the row or column in the grid width, thereby determining the width of the row or column.

**Figure 3** Example of the proportion of rows and columns

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/QUtzoow5TeyO8zcUzO96PQ/en-us_image_0000002800109090.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=95CA727F68424BD4D676C7521A95C5F27D0F95DAAEDC96237E9EE61A0B847B20)

The preceding figure shows a grid layout with three rows and three columns. The grid layout is divided into three parts in the vertical direction with each row taking up 1/3, and four parts in the horizontal direction with the first column taking up 1/4, the second column 2/4, and the third column 1/4.

This layout can be implemented by setting **rowsTemplate** to **'1fr 1fr 1fr'** and **columnsTemplate** to **'1fr 2fr 1fr'**.

```
Grid() {
  // ···
}
.rowsTemplate('1fr 1fr 1fr')
.columnsTemplate('1fr 2fr 1fr')
```

When **rowsTemplate** or **columnsTemplate** is set for the **Grid** component, its **layoutDirection**, **maxCount**, **minCount**, and **cellLength** attributes do not take effect. For details about the attributes, see [Grid Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#attributes).

#### Setting the Number of Rows and Columns Occupied by a Child Component

In real-world applications, an uneven grid layout, where grid cells span a varying number of cells and rows, is as common as its even counterpart. To allow a single grid cell in a grid to span multiple rows or columns, passing appropriate [GridLayoutOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#gridlayoutoptions10) when creating the grid. Use **irregularIndexes** and **onGetIrregularSizeByIndex** for grids with only **rowsTemplate** or **columnsTemplate**, and **onGetRectByIndex** for grids with both.

**Figure 4** Uneven grid layout

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/ixDNOE1_So6itgN0UrUz1A/en-us_image_0000002828548985.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=0845E61DF751EF3636D19D60FB14C9FC6826A4F46530962C7AD8F9870DB470DC)

A common application with an uneven grid layout is the calculator. As shown in the following figure, the **0** key spans the first and second columns, and the **=** key spans the fifth and sixth rows. For a grid layout created using the **Grid** component, the row and column numbers start from 0 and increase incrementally.

**Figure 5** Calculator

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/0XJ49_0iQTSucIEH6snBtA/en-us_image_0000002828668911.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9A52E6B361C7C5F16D48873A7147B6B26351092A4DCEDE10578C5755AD7F385)

In the grid, use the **onGetRectByIndex** callback to return the array [rowStart, columnStart, rowSpan, columnSpan] to achieve a layout that spans rows and columns, wherein **rowStart** and **columnStart** indicate the start row and column numbers of the current element, and **rowSpan** and **columnSpan** indicate how many rows and columns the current element spans.

To make the **0** key span across the first and second columns, and the **=** key span across the fifth and sixth rows, set **onGetRectByIndex** for **0** and **=** as follows: for **0**, set **rowStart** and **columnStart** at **6** and **0**, and **rowSpan** and **columnSpan** at **1** and **2**; for **=**, set **rowStart** and **columnStart** at **5** and **3**, and **rowSpan** and **columnSpan** at **2** and **1**.

```
layoutOptions: GridLayoutOptions = {
  regularSize: [1, 1],
  onGetRectByIndex: (index: number) => {
  // ···
    if (index == key1) { // key1 is the index of the 0 key.
      return [6, 0, 1, 2];
    } else if (index == key2) { // key2 is the index of the = key.
      return [5, 3, 2, 1];
    }
    // ···
    // Here, you need to return the positions of other items based on the specific layout.
  }
}
// ···
Grid(undefined, this.layoutOptions) {
  // ···
}
.columnsTemplate('1fr 1fr 1fr 1fr')
.rowsTemplate('1fr 1fr 1fr 1fr 1fr 1fr 1fr')
```

#### Setting the Main Axis Direction

When neither the number nor proportion is set for rows and columns in a grid layout, you can use the [layoutDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#layoutdirection8) attribute to set the main axis direction and thereby specify the arrangement mode of child components. In addition, you can use the [minCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#mincount8) and [maxCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#maxcount8) attributes to restrict the number of grid cells along the main axis.

**Figure 6** Main axis direction

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/rVXcBHmMSrO2vXPpYwwMCA/en-us_image_0000002800269030.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=40CFF08DC3DA1C62D1CF50962C78380A043EAB0B5FCE610467D5CB152980DE33)

When **layoutDirection** is set to **Row**, child components are arranged from left to right. When a row is full, a new row is added. When **layoutDirection** is set to **Column**, child components are arranged from top to bottom. When a column is full, a new column is added. In this example, the **maxCount** attribute is set to **3**, indicating that the maximum number of grid cells displayed along the main axis is 3.

```
Grid() {
  // ···
}
.maxCount(3)
.layoutDirection(GridDirection.Row)
```

- The layoutDirection attribute takes effect only when rowsTemplate and columnsTemplate are not set. In this case, child components are arranged in the direction set by layoutDirection.
- When only rowsTemplate is set, the main axis of the grid runs in the horizontal direction, and the cross axis runs in the vertical direction.
- When only columnsTemplate is set, the main axis of the grid runs in the vertical direction, and the cross axis runs in the horizontal direction.

#### Displaying Data in a Grid Layout

The grid layout organizes its internal elements in two-dimensional layout mode, as shown in the following figure.

**Figure 7** General office services

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/dC_xSsbFR9q-ikZduG5v3Q/en-us_image_0000002800109092.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FA691975F494141CAE0C4AEFD4CE41F899E153006560E49915DF77578DC62AA)

The **Grid** component can display a group of **GridItem** child components in two-dimensional layout mode.

```
Grid() {
  GridItem() {
    // The value in the app.string.Meeting resource file is 'Conference'.
    Text($r('app.string.Meeting'))
    // ...
  }

  GridItem() {
    // The value in the app.string.Check_in resource file is 'Sign-in'.
    Text($r('app.string.Check_in'))
    // ...
  }

  GridItem() {
    // The value in the app.string.Voting resource file is 'Vote'.
    Text($r('app.string.Voting'))
    // ...
  }

  GridItem() {
    // The value in the app.string.Printing resource file is 'Print'.
    Text($r('app.string.Printing'))
    // ...
  }
}
// ...
.rowsTemplate('1fr 1fr')
.columnsTemplate('1fr 1fr')
```

For multiple **GridItem** components with similar content structures, you are advised to nest them in **ForEach** statements to reduce repeated code.

```
@Entry
@Component
export struct DataInGrid {
  // ...

  @State services: Array<string> = [
    // The value in the app.string.Meeting resource file is 'Conference'.
    this.context!.resourceManager.getStringSync($r('app.string.Meeting').id),
    // The value in the app.string.Check_in resource file is 'Sign-in'.
    this.context!.resourceManager.getStringSync($r('app.string.Check_in').id),
    // The value in the app.string.Voting resource file is 'Vote'.
    this.context!.resourceManager.getStringSync($r('app.string.Voting').id),
    // The value in the app.string.Printing resource file is 'Print'.
    this.context!.resourceManager.getStringSync($r('app.string.Printing').id)
  ];
  // ...

  build() {
    // ...
      Column() {
        // ...
          Grid() {
            ForEach(this.services, (service: string) => {
              GridItem() {
                Text(service)
              }
              // ...
            }, (service: string): string => service)
          }
          .rowsTemplate(('1fr 1fr') as string)
          .columnsTemplate(('1fr 1fr') as string)
          // ...
      }
      // ...
  }
}
```

#### Setting the Gap Between Rows and Columns

The horizontal spacing between two grid cells is called row spacing, and the vertical spacing is called column spacing, as shown in the following figure.

**Figure 8** Row spacing and column spacing

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/dxsp2cn3TG235qvzTjU9Bw/en-us_image_0000002828548987.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=28873E84956DB889A80522CE5D452B50E93C4846760E8BFFC7E62B0664A47ACA)

To configure the row and column spacing of a grid layout, use the [rowsGap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#rowsgap) and [columnsGap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#columnsgap) attributes of the **Grid** component. In the calculator shown in Figure 5, the row spacing is 15 vp, and the column spacing is 10vp.

```
Grid() {
  // ···
}
.columnsGap(10)
.rowsGap(15)
```

#### Building a Scrollable Grid Layout

The scrollable grid layout is often used on the file list, product list, video list, and similar pages, as shown in the following figure. When only the number or proportion is set for rows and columns, that is, only the **rowsTemplate** or **columnsTemplate** attribute is set, the elements in the grid are arranged in the configured direction. When the content goes beyond the display area, the grid can be scrolled.

If **columnsTemplate** is set, the grid scrolls vertically. If **rowsTemplate** is set, the grid scrolls horizontally.

In the horizontal scrollable grid layout shown in the preceding figure, **rowsTemplate** is set but **columnsTemplate** is not. When the content exceeds the width of the grid, the grid can scroll horizontally to display the content outside of the display area.

```
@Entry
@Component
export struct ScrollableGrid {
  // ...
  @State services: Array<string> = [
    // Replace $r('app.string.Live_Streaming') with the actual resource file. In this example, the value of the resource file is "Live streaming."
    this.context!.resourceManager.getStringSync($r('app.string.Live_Streaming').id),
    // Replace $r('app.string.Imported') with the actual resource file. In this example, the value of the resource file is "Import."
    this.context!.resourceManager.getStringSync($r('app.string.Imported').id)
    ];
  // ...
  build() {
    // ...

      Column({ space: 5 }) {
        // ...

          Grid() {
            ForEach(this.services, (service: string, index: number) => {
              GridItem() {
                // ...
              }
              .width('25%')
              // ...
            }, (service: string): string => service)
          }
          .rowsTemplate('1fr 1fr') // Set only the rowsTemplate attribute. When the content exceeds the display area of the grid, the grid can be scrolled horizontally.
          .rowsGap(15)

          // ...
        }
      }
      // ...
}
```

#### Controlling the Scrolling Position

Similar to the Back to top button in a list layout, the feature of controlling the scrolling position is commonly used in the grid layout, for example, page turning in the calendar application, as shown below.

**Figure 10** Page turning in the calendar application

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/uMZ9AjUmSJCPy0uNWvHOeg/en-us_image_0000002828668915.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B71AF247A7B7CE1B600E6A37418C01CC423EF762F6167C05FD625E0C764DC899)

When the **Grid** component is initialized, it can be bound to a [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) object for scrolling control. In this example, the [scrollPage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrollpage9) API of the **Scroller** object is used to turn pages.

```
private scroller: Scroller = new Scroller();
```

On the calendar page, when a user clicks the **Next** button, the application responds to the click event by setting the **next** parameter in the **scrollPage** API to **true** to scroll to the next page.

```
Column({ space: 5 }){
  Grid(this.scroller) {
    // ...
  }
  .columnsTemplate('1fr 1fr 1fr 1fr 1fr 1fr 1fr')
  // ...
  Row({ space: 20 }) {
    // Replace $r('app.string.Previous_Page') with the actual resource file. In this example, the value in the resource file is "Previous."
    Button($r('app.string.Previous_Page'))
      .onClick(() => {
        this.scroller.scrollPage({
          next: false
        });
      })
    // Replace $r('app.string.Next_page') with the actual resource file. In this example, the value in the resource file is "Next."
    Button($r('app.string.Next_page'))
      .onClick(() => {
        this.scroller.scrollPage({
          next: true
        });
      })
  }
}
```

#### Adding an External Scrollbar

To add an external scrollbar to a [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component, you can use the [ScrollBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-scrollbar) component. By binding both the **Grid** and **ScrollBar** components to the same [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) object, you can ensure they stay synchronized.

1. Create a [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) object named **gridScroller**.
  ```
  private gridScroller: Scroller = new Scroller();
  ```
2. Bind the **gridScroller** object to the **Grid** component using the [scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#apis) parameter.
  ```
  // Use gridScroller to initialize the scroller parameter to bind it with the Grid component.
  Grid( this.gridScroller) {
  // ···
  }
  ```
3. Bind the **gridScroller** object to the **ScrollBar** component using the [scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-scrollbar#scrollbaroptions) parameter.
  ```
  // Use gridScroller to initialize the scroller parameter to bind it with the ScrollBar component.
  ScrollBar({ scroller: this.gridScroller })
  ```

**Figure 11** External scrollbar of the Grid component

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/YpCJM5vGTWefjBVe7-E4fQ/en-us_image_0000002800269032.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F26B00EF310622420F4BA1CF79D8611E3750A1B62DD755269E386CE02097817)

- The ScrollBar component can also be used with other scrollable components such as ArcList, List, Scroll, and WaterFlow.
- On devices with circular screens, you can use the Grid component with the ArcScrollBar component to add an arc scrollbar to your grid layout. For details, see Adding an External Scrollbar: ArcScrollBar.

#### Multi‑Selection by Swiping

Starting from API version 26.0.0, the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component supports finger‑swipe multi‑select in edit mode. After entering edit mode, users can swipe a single finger across multiple [GridItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-griditem) components to batch select or deselect grid items. The application can set whether each **GridItem** is selectable and record the selected items via callbacks. This capability is suitable for scenarios such as photo albums, file managers, video lists, and other use cases that require consecutive batch selection of grid items.

**Effect of selecting multiple grid items by swiping**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/yDqWazEpT7WhRnvKyXpocQ/en-us_image_0000002800109094.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC8923A7453D02D38A86134328E6877DE6D28B94336EA51234E13B5D41F8090A)

#### Setting the Edit Mode

Call [enableEditMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#enableeditmode) to set whether to enter the edit mode. When set to **true**, the Grid enters edit mode, allowing users to swipe a single finger over multiple **GridItem** components to batch select or deselect them; when set to **false**, the Grid exits edit mode. Use [onEditModeChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#oneditmodechange) to listen for edit‑mode changes and synchronise changes triggered by system back, swipe‑back, or two‑finger swipe gestures with your application state.

Configure multi‑select behaviour in edit mode via [editModeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#editmodeoptions23). The **editModeOptions** object provides two swipe‑related parameters: **useDefaultMultiSelectStyle** and **enableTwoFingerMultiSelect**, both defaulting to **true**. The former controls whether the system check box is displayed at the bottom‑right corner of each **GridItem**; the latter controls whether users can automatically enter edit mode and perform multi‑selection by swiping with two fingers. If you need a custom style, set **useDefaultMultiSelectStyle** to **false**. If you want to disable the two‑finger swipe‑to‑enter‑edit‑mode behaviour, set **enableTwoFingerMultiSelect** to **false**.

```
Grid() {
  // ...
}
.enableEditMode(this.enableEditMode)
.onEditModeChange((enabled: boolean) => {
  this.setEditMode(enabled);
})
.editModeOptions({ useDefaultMultiSelectStyle: true, enableTwoFingerMultiSelect: true })
```

#### Recording Grid Item Selection Results

Configure [selectable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-griditem#selectable8), [selected](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-griditem#selected10), and [onSelect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-griditem#onselect8) on **GridItem**. The **selectable** attribute is used to set whether a grid item is selectable, and the **selected** attribute is used to set whether a grid item is currently selected. During swipe multi‑selection, the component triggers the **onSelect** callback. Your application can record the latest selection state for each grid item inside this callback.

```
GridItem() {
  this.GridCard(item, index)
}
.selectable(true)
.selected(this.isSelected(item.id))
.onSelect((selected: boolean) => {
  this.updateSelected(item.id, selected);
})
```

- It is recommended to use a unique identifier that does not change with the item's position (e.g., a file ID) to record selection results. Avoid relying solely on the current index, as this may cause selected items to become misaligned after dynamic insertion or deletion of data.
- If your service logic requires preserving selection results after exiting edit mode, you can save them in the onEditModeChange callback.
- When using LazyForEach, after the data source changes, you must notify the component to refresh via DataChangeListener to ensure that grid‑item states remain consistent with the data source during swipe multi‑selection.

#### Performance Optimization

Just as [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach) is recommended for [handling a long list](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-list#handling-a-long-list), [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach) is recommended for a scrolling grid layout when a large number of grid items are involved.

For details about the implementation of on-demand loading optimization, see the example in [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach).

When the grid is rendered in lazy loading mode, to improve the grid scrolling experience and minimize white blocks during grid scrolling, you can use the [cachedCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#cachedcount) attribute of the **Grid** component. This attribute sets the number of grid items preloaded outside of the screen and is valid only in [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach).

Specifically, the number of the grid items to cache before and after the currently displayed one equals the value of **cachedCount** multiplied by the number of columns. Grid items that exceed the display and cache range are released.

```
Grid() {
  LazyForEach(this.dataSource, () => {
    GridItem() {
    }
  })
}
.cachedCount(3)
```

A greater **cachedCount** value may result in higher CPU and memory overhead of the UI. Adjust the value by taking into account both the comprehensive performance and user experience.

#### Sample Code

- Grid-based Nested Hybrid Layout
