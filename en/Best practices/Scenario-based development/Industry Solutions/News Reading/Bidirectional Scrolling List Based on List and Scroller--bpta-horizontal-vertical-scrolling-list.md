---
title: "Bidirectional Scrolling List Based on List and Scroller"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-horizontal-vertical-scrolling-list
fileName: bpta-horizontal-vertical-scrolling-list
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > News Reading"
updated: "2026-11-23 13:52:34"
---
# Bidirectional Scrolling List Based on List and Scroller

#### Overview

During mobile app development, table data that contains multiple rows and columns often needs to be displayed, such as vehicle parameter tables and stock information tables. The data volume of such tables is usually large, and the number of rows and columns far exceeds the display range of the screen. Therefore, both vertical and horizontal scrolling need to be supported so that users can view the complete information.

However, when a table needs to support both vertical and horizontal scrolling (referred to as bidirectional scrolling in the following), a single list component cannot meet the requirements. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/u-yNIDPnTxOe-mUrSzoBdQ/en-us_image_0000002823964879.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=12BB4742D6CEEDCE5030DBD7CEC9398B5FCDDD2D079F370433962C63E93A70AC)

This document describes how to encapsulate the core component [DualScrollTable](https://gitcode.com/HarmonyOS_Samples/DualScrollList/blob/master/tableview/src/main/ets/components/DualScrollTable.ets) (bidirectional scrolling list component) based on the **List** component and **Scroller** controller. This solution provides a bidirectional scrolling list that meets basic features, helping you quickly implement bidirectional scrolling in tables.

[DualScrollTable](https://gitcode.com/HarmonyOS_Samples/DualScrollList/blob/master/tableview/src/main/ets/components/DualScrollTable.ets) provides the following core features:

- Horizontal scrolling linkage: The column headers at the top, the sublist of the current row, and the sublists of other rows scroll synchronously to ensure column alignment.
- Vertical scrolling linkage: The row names on the left and the data rows on the right scroll synchronously to ensure row alignment.
- Custom table style: You can configure the appearance of group headers, borders, and text styles, such as the color, font size, and size.

#### How to Implement

[DualScrollTable](https://gitcode.com/HarmonyOS_Samples/DualScrollList/blob/master/tableview/src/main/ets/components/DualScrollTable.ets) splits the table into three independent list areas: a horizontal list at the top and left and right partitions at the bottom. Each **List** or **Scroll** component is equipped with an independent [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) controller. The [onScrollFrameBegin()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#onscrollframebegin9) callback is used to intercept the offset before the list scrolling starts, and then the [scrollTo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrollto) API is used to synchronize the offset to the associated list, implementing horizontal and vertical bidirectional linkage.

#### Layout Structure

The layout architecture of the bidirectional scrolling list uses a three-area design: a horizontal list at the top and left and right partitions at the bottom.

- Area at the top: horizontal scrolling list (TopList), which displays column titles (such as vehicle model names). The "Parameter/Model" title is fixed on the left.
- Area on the left at the bottom: vertical scrolling list (LeftList), which displays row titles (such as vehicle parameter names).
- Area on the right at the bottom: vertical/horizontal scrolling list (RightList). The outer layer is a horizontally arranged Scroll component that controls the horizontal scrolling of RightList. The inner layer is a vertically arranged List component that controls the vertical scrolling of RightList. Each ListItem of the List component has an embedded horizontally scrolling RightSubList to display all column data (such as vehicle parameters) in the row.

The following figure shows the overall layout structure of the list.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/NB0X6i0jRwadvqZWaoqkdA/en-us_image_0000002795404888.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CB1AC56A9C6FCB73F10E350A7019FCDCA3ED72141C062BA2861F26DE60C5710)

#### Key APIs and Modules

- List component: a scrolling list container that supports horizontal (Axis.Horizontal) and vertical (Axis.Vertical) scrolling directions.
- Scroller controller: a scrolling controller of the List component, which provides methods such as scrollTo() and currentOffset() to accurately control the scrolling position.
- onScrollFrameBegin(): a callback API of the List component, which is triggered before each frame of scrolling starts. It can intercept and modify the scrolling offset, serving as the core entry for implementing scrolling synchronization.
- LazyForEach (lazy loading data): a high-performance list rendering mode that works with component reuse to improve the rendering performance of long lists.
- @ReusableV2 decorator: V2 component reuse: Use component reuse to optimize the rendering performance of long lists.

#### Timing Diagram for Synchronous Scrolling

The following figure shows the timing diagram for synchronous scrolling.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/e7OoHQ04RMSxnMgtfz5YEw/en-us_image_0000002795404890.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BB8492A843E5852C409F907817A00ACEA699CF7D1ABB8CC23388929840358CE)

- When scrolling TopList horizontally, intercept the scroll offset using the onScrollFrameBegin() callback and call the scrollTo() method of RightList to synchronize the horizontal scrolling.
- When scrolling RightList horizontally, intercept the scroll offset using the onScrollFrameBegin() callback and call the scrollTo() method of TopList to synchronize the horizontal scrolling.
- When scrolling LeftList vertically, intercept the scroll offset using the onScrollFrameBegin() callback and call the scrollTo() method of RightList to synchronize the vertical scrolling.
- When scrolling RightList vertically, intercept the scroll offset using the onScrollFrameBegin() callback and call the scrollTo() method of LeftList to synchronize the vertical scrolling.

#### Implementing a Custom Bidirectional Scrolling List

This section describes the key code and steps for encapsulating the bidirectional scrolling list component **DualScrollTable**. For details about the code implementation, see the [sample code](#section91421919195114). To help you understand the content of this section, the following describes several key custom code classes:

- DualScrollTable: encapsulates the bidirectional scrolling list component for use in different scenarios.
- BaseTableViewModel: defines the Scroller objects of lists in different areas and the method for synchronizing scrolling between lists. It is mainly used to control list scrolling.
- TableDataModel: contains the definition of the list data structure and the method for obtaining list data.

#### Defining Data Types and Layout Configuration

Define the **TableGroup** and **TableRow** classes in **TableDataModel** to encapsulate group data and row data. Each row is associated with the horizontal scrolling synchronization logic through the **Scroller** controller.

```
/**
 * Table group data
 * Used to store the group name and array of parameter items under this group
 */
export class TableGroup {
  /**
   * Unique identifier for the group, used as LazyForEach key for stable component reuse
   */
  public id: string = '';
  /**
   * List data group name, e.g.: Basic Info, Body, Engine
   */
  public sticky: string = '';
  /**
   * Group data array, detailed parameters for different parameter items
   */
  public sub: TableRow[] = [];
  /**
   * Group sub data DataSource for inner LazyForEach rendering
   */
  public subDataSource: BasicDataSource<TableRow> = new BasicDataSource<TableRow>();

}
```

```
/**
 * Table row data
 * Used to store the name and info for each parameter item
 */
export class TableRow {
  /**
   * Unique identifier for the row, used as LazyForEach key for stable component reuse
   */
  public id: string = '';
  /**
   * Parameter item name, e.g.: Dealer Quote, Stock Name
   */
  public part: string = '';
  /**
   * Detailed parameter info array, corresponding to parameter values for each column
   */
  public info: string[] = [];
  /**
   * Cell text color array, corresponding one-to-one with the info array
   * When not set, default cell color is used in RightSubList
   */
  public cellFontColors: ResourceColor[] = [];
}
```

Define the **TableSceneConfig** API in **DualScrollTable** to customize the table style, including whether to display the divider line and the table width and height.

```
/**
 * Table scene configuration interface
 * Used to customize display differences for different scenarios
 */
export interface TableSceneConfig {
  /**
   * Whether to use grouped list (ListItemGroup + sticky headers).
   * true: grouped list for multi-section tables (e.g. car spec).
   * false: flat list without ListItemGroup (e.g. stock table).
   */
  showGroupHeader: boolean;

  /**
   * Whether to show top list top border
   */
  showTopListTopBorder: boolean;

  /**
   * Whether to show top list bottom border
   */
  showTopListBottomBorder: boolean;

  /**
   * Whether to show vertical divider lines (column dividers)
   */
  showVerticalLine?: boolean;

  /**
   * Text style configuration
   */
  textStyleConfig?: TextStyleConfig;

  /**
   * Layout dimension configuration
   */
  layoutConfig: TableLayoutConfig;
}
```

```
/**
 * Table layout configuration interface
 * Defines the dimensions of each table area to ensure row and column alignment
 */
export interface TableLayoutConfig {
  /**
   * Top horizontal list height (vp), also controls left title area height
   */
  topListHeight: number;

  /**
   * Left vertical list width (vp), also controls top title area width
   */
  leftListWidth: number;

  /**
   * Sub-component width (vp), shared by top list items and bottom sub-list items to ensure column alignment
   */
  listItemWidth: number;

  /**
   * Sub-list row height (vp), shared by left list rows and bottom sub-list rows to ensure row alignment
   */
  subListHeight: number;

  /**
   * Group header height (vp)
   */
  groupHeaderHeight?: number;
}
```

#### Loading List Data

The **loadTableData()** method is defined in **TableDataModel**. It is responsible for reading JSON files from the local **rawfile** directory and parsing them.

In this example, local simulated data (stored in the **rawfile** directory of the project) is used for demonstration. In actual development, you can reconstruct the **loadTableData()** method based on service requirements. For example, you can replace it with a method that asynchronously obtains data from a network API.

```
export class TableDataModel {
  /**
   * Load table data
   * @param context Application context
   * @param jsonFileName JSON data file name
   * @returns Group data array
   */
  static loadTableData(context: Context, jsonFileName: string): TableGroup[] {
    const groupDataArray: TableGroup[] = [];
    try {
      // 1. Read raw byte data of JSON file from rawfile
      const jsonData: Uint8Array = context.resourceManager.getRawFileContentSync(jsonFileName);
      // 2. Decode byte data to UTF-8 string
      const stringData: string = util.TextDecoder.create('utf-8').decodeToString(jsonData);
      // 3. Parse JSON string to raw data object array
      const rawData: RawTableData[] = JSON.parse(stringData) as RawTableData[];
      // 4. Convert raw data to model objects
      rawData.forEach((dataItem: RawTableData, groupIndex: number) => {
        const groupData: TableGroup = new TableGroup();
        groupData.id = `group_${groupIndex}`;
        groupData.sticky = dataItem.sticky;
        groupData.sub = dataItem.sub.map((subItem: RawTableItem, subIndex: number) => {
          const item: TableRow = new TableRow();
          item.id = `row_${groupIndex}_${subIndex}`;
          item.part = subItem.part;
          item.info = subItem.info;
          return item;
        });
        groupDataArray.push(groupData);
      });
    } catch (error) {
      const err: BusinessError = error as BusinessError;
      Logger.error(TAG, `loadTableData error: ${err.code}, ${err.message}.`);
    }
    return groupDataArray;
  }
}
```

#### Building the Layout List

In **DualScrollTable**, use the layout for column nesting row. Place the **TopList** horizontal list at the top, and place the **LeftList** and **RightList** horizontally in the **Row** at the bottom. Define the parameters of the **BaseTableViewModel** object for calling the synchronous scrolling method in the list component later. Define the parameters of the **TableSceneConfig** object for customizing the table style later.

```
export struct DualScrollTable {
  /**
   * ViewModel instance, provides data and scroll synchronization logic,
   * must be provided externally with concrete implementation
   */
  @Param @Require viewModel: BaseTableViewModel;
  /**
   * Scene configuration
   */
  @Param config: TableSceneConfig = {
    // ...
  };
  // ...
  build() {
    Column() {
      this.TopList();
      Row() {
        this.LeftList();
        this.RightList();
      }
      .layoutWeight(1)
    }
  }
  // ...
}
```

The following uses **TopList** as an example to describe the UI layout and list loading. This section focuses on the implementation of list linkage. For details about the UI layout implementation, see the [sample code](#section91421919195114). The **TopList** is implemented through the following capabilities:

- Uses LazyForEach to render the list cyclically, improving the overall performance of the list.
- Bind the Scroller object topListScroller to List to implement scrolling linkage with other lists.
- Set configurable parameters for the list, such as the table width (itemWidth), text color (fontColor), and font size (fontSize).

```
@Builder
TopList() {
  Row() {
    this.TopListHeader(this.viewModel.leftTitle);
    List({ scroller: this.viewModel.topListScroller }) {
      LazyForEach(this.viewModel.topListDataSource,
        (item: ResourceStr, _index: number) => {
          ListItem() {
             TopListItem({
              info: item,
              itemWidth: this.config.layoutConfig.listItemWidth,
              fontColor: this.config.textStyleConfig?.topListItemFontColor ?? DEFAULT_TOP_LIST_ITEM_FONT_COLOR,
              fontSize: this.config.textStyleConfig?.topListItemFontSize ?? $r('sys.float.Body_L'),
              fontWeight: this.config.textStyleConfig?.topListItemFontWeight ?? FontWeight.Medium
            }).reuse({ reuseId: () => TOP_TABLE_CELL_REUSE_ID })
          }
        },
        (_item: ResourceStr, index: number) => `top_${index}`)
    }
    .cachedCount(CommonConstants.LIST_HORIZONTAL_CACHED_COUNT)
    .listDirection(Axis.Horizontal)
    .width(`calc(100% - ${this.config.layoutConfig.leftListWidth}vp)`)
    .height('100%')
    // ...
}
```

#### Defining the Scroll Controller Object

Define the scroll controller object for each list area in **BaseTableViewModel** to control the horizontal and vertical linkage of the list.

```
/**
 * Dual scroll table ViewModel base class
 * Provides common data loading and scroll synchronization logic
 */
export class BaseTableViewModel {
  /**
   * Top list horizontal scroller, syncs with rightAreaScroller
   */
  public topListScroller: Scroller = new Scroller();
  /**
   * Right area horizontal scroller, syncs with topListScroller
   */
  public rightAreaScroller: Scroller = new Scroller();
  /**
   * Left list vertical scroller, syncs with rightListScroller
   */
  public leftListScroller: Scroller = new Scroller();
  /**
   * Right list vertical scroller, syncs with leftListScroller
   */
  public rightListScroller: Scroller = new Scroller();
  // ...
}
```

#### Synchronizing the Horizontal List Scrolling

1. When the TopList scrolls horizontally, the RightList at the bottom scrolls synchronously.
  Obtain the estimated scroll offset of the list in the [onScrollFrameBegin()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#onscrollframebegin9) callback of the **TopList**, and call **syncTopListScrollToSubList()** to synchronize the horizontal scrolling position of the **RightList**.
  ```
  @Builder
  TopList() {
    Row() {
      this.TopListHeader(this.viewModel.leftTitle);
      List({ scroller: this.viewModel.topListScroller }) {
        // ...
      }
      // ...
      // Triggered before list scrolls, the list will scroll according to the actual scroll amount returned
      .onScrollFrameBegin((offset: number, _state: ScrollState) => {
        this.viewModel.syncTopListScrollToSubList(offset);
        return { offsetRemain: offset };
      })
    }
    // ...
  }
  ```
  Call the **scrollTo()** method of the scroll controller **rightAreaScroller** of the **Scroll** component in the **RightList** to implement horizontal synchronous scrolling.
  ```
  public syncTopListScrollToSubList(offsetX: number): void {
    // Calculate target xOffset = current offset + per-frame delta
    const xOffset: number = offsetX + this.topListScroller.currentOffset().xOffset;
    this.scrollToX(this.rightAreaScroller, xOffset);
  }
  ```
  ```
  private scrollToX(scroller: Scroller, xOffset: number): void {
    // ...
    scroller.scrollTo({ xOffset: xOffset, yOffset: 0, animation: false });
  }
  ```
2. When the RightList is scrolled horizontally, the TopList scrolls synchronously.
  When the **RightList** is scrolled horizontally, the **Scroll** component scrolls together with all **RightSubList** components. Therefore, you need to obtain the estimated scroll offset of the list in the [onScrollFrameBegin()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#onscrollframebegin9) callback of the **Scroll** component and call the **syncSubListScrollToTopList()** method to synchronize the scrolling of the **TopList**.
  ```
  @Builder
  RightGroupList() {
    Scroll(this.viewModel.rightAreaScroller) {
      List({ scroller: this.viewModel.rightListScroller }) {
        // ...
      }
      .onScrollFrameBegin((offset: number, _state: ScrollState) => {
        this.viewModel.syncRightListScrollToLeftList(offset);
        return { offsetRemain: offset };
      })
      // ...
    }
    // ...
  }
  ```
  Call the [scrollTo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrollto) method of **topListScroller** in **syncSubListScrollToTopList()** to synchronize the horizontal scrolling of the **TopList**.
  ```
  public syncSubListScrollToTopList(offsetX: number): void {
    // Calculate target xOffset = current offset + per-frame delta
    const xOffset: number = offsetX + this.rightAreaScroller.currentOffset().xOffset;
    this.scrollToX(this.topListScroller, xOffset);
  }
  ```
  ```
  private scrollToX(scroller: Scroller, xOffset: number): void {
    // ...
    scroller.scrollTo({ xOffset: xOffset, yOffset: 0, animation: false });
  }
  ```

#### Synchronizing the Vertical List Scrolling

1. When the LeftList is scrolled vertically, the RightList is scrolled vertically synchronously.
  Obtain the estimated scroll offset of the list in the [onScrollFrameBegin()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#onscrollframebegin9) callback of the **LeftList** and call the **syncBottomLeftScroll()** method.
  ```
  @Builder
  LeftGroupList() {
    List({ scroller: this.viewModel.leftListScroller }) {
      // ...
    }
    .onScrollFrameBegin((offset: number, _state: ScrollState) => {
      this.viewModel.syncLeftListScrollToRightList(offset);
      return { offsetRemain: offset };
    })
    // ...
  }
  ```
  Call the [scrollTo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrollto) method of **rightListScroller** in **syncLeftListScrollToRightList()** to synchronize the vertical scrolling of the **RightList**.
  ```
  public syncLeftListScrollToRightList(offset: number): void {
    // Calculate target yOffset = current offset + per-frame delta
    const yOffset: number = this.leftListScroller.currentOffset().yOffset + offset;
    this.scrollToY(this.rightListScroller, yOffset);
  }
  ```
  ```
  private scrollToY(scroller: Scroller, yOffset: number): void {
    // ...
    scroller.scrollTo({ xOffset: 0, yOffset: yOffset, animation: false });
  }
  ```
2. When the RightList is scrolled vertically, the LeftList is scrolled vertically synchronously.
  Obtain the estimated scroll offset of the list in the [onScrollFrameBegin()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#onscrollframebegin9) callback of the **RightList** and call the **syncBottomRightScroll()** method.
  ```
  @Builder
  RightGroupList() {
    Scroll(this.viewModel.rightAreaScroller) {
      List({ scroller: this.viewModel.rightListScroller }) {
        // ...
      }
      .onScrollFrameBegin((offset: number, _state: ScrollState) => {
        this.viewModel.syncRightListScrollToLeftList(offset);
        return { offsetRemain: offset };
      })
      // ...
    }
    // ...
  }
  ```
  Call the [scrollTo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrollto) method of **leftListScroller** in **syncRightListScrollToLeftList()** to synchronize the vertical scrolling of the **LeftList**.
  ```
  public syncRightListScrollToLeftList(offset: number): void {
    // Calculate target yOffset = current offset + per-frame delta
    const yOffset: number = this.rightListScroller.currentOffset().yOffset + offset;
    this.scrollToY(this.leftListScroller, yOffset);
  }
  ```
  ```
  private scrollToY(scroller: Scroller, yOffset: number): void {
    // ...
    scroller.scrollTo({ xOffset: 0, yOffset: yOffset, animation: false });
  }
  ```

The preceding describes how to encapsulate the **DualScrollTable** component. The following describes how to use this component to implement the vehicle parameter table and stock information table scenarios.

#### Stock Information Table

#### When to Use

In stock marketing, indicators such as the latest price, price change, and price change rate of multiple stocks need to be displayed horizontally. In this scenario, the group header and column divider are not enabled, and the table layout size is more compact. The following figure shows the stock information table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/xwVynWgfRtmllg6hF1pnZQ/en-us_image_0000002823964881.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=F60C3DE4489C34FF5EF367BDCB6CAD6F21FD3728C699E9CFC112D41C20424805)

#### How to Develop

1. Create StockInfoTableViewModel and load stock data.
  Inherit **BaseTableViewModel** and call the **loadData()** method in the **loadTableData()** method to load the **stock.json** data.
  ```
  /**
   * Stock info table column data
   */
  const STOCK_TOP_LIST_DATA: ResourceStr[] = [
    $r('app.string.stock_latest_price'),
    $r('app.string.stock_change'),
    $r('app.string.stock_change_rate'),
    $r('app.string.stock_total_volume'),
    $r('app.string.stock_current_volume'),
    $r('app.string.stock_turnover'),
    $r('app.string.stock_highest'),
    $r('app.string.stock_lowest'),
    $r('app.string.stock_today_open')
  ];
  
  /**
   * Stock info table ViewModel
   * Manages stock data loading and rise/fall color parsing
   */
  export default class StockInfoTableViewModel extends BaseTableViewModel {
    /**
     * Load table data
     * Initialize column headers and left title, load stock data from stock.json, and parse rise/fall colors
     * @param context Application context
     */
    public loadTableData(context: Context): void {
      this.loadData(context, 'stock.json');
      this.resolveCellFontColors();
      this.topListData = STOCK_TOP_LIST_DATA;
      this.leftTitle = $r('app.string.stock_name_title');
      this.syncTopListDataSource();
    }
    // ...
  }
  ```
2. Set the parameters for the stock table scenario.
  Use **TableSceneConfig** to hide the following elements:
  - Group header (showGroupHeader): false
  - Top border of the top list (showTopListTopBorder): false
  - Bottom border of the top list (showTopListBottomBorder): false
  - Vertical divider of the list (showVerticalLine): false
  Use **LayoutConfig** to configure the size of each area in the list:
  - Height of the top list (topListHeight): 60 vp
  - Width of the left list (leftListWidth): 90 vp
  - Column width of the list (listItemWidth): 100 vp
  - Row height of the list (subListHeight): 60 vp
  ```
  @ComponentV2
  struct StockInfoTable {
    /**
     * ViewModel instance
     */
    private viewModel: StockInfoTableViewModel = new StockInfoTableViewModel();
    // ...
    /**
      * Table scene configuration
     */
    private config: TableSceneConfig = {
      showGroupHeader: false,
      showTopListTopBorder: false,
      showTopListBottomBorder: false,
      showVerticalLine: false,
      layoutConfig: {
        topListHeight: 60,
        leftListWidth: 90,
        listItemWidth: 100,
        subListHeight: 60
      }
    };
    // ...
  }
  ```
3. Build the StockInfoTable page and connect it to DualScrollTable.
  Add the **StockTableToolbar** component and **DualScrollTable** component to **NavDestination**, and call the **viewModel.loadTableData()** method in the **aboutToAppear()** method to load data.
  ```
  @ComponentV2
  struct StockInfoTable {
    /**
     * ViewModel instance
     */
    private viewModel: StockInfoTableViewModel = new StockInfoTableViewModel();
    /**
     * UIAbility context, used to get resources
     */
    private context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    /**
      * Table scene configuration
     */
    private config: TableSceneConfig = {
      // ...
    };
    aboutToAppear(): void {
      this.viewModel.loadTableData(this.context);
    }
    // ...
  
    build() {
      NavDestination() {
        Column() {
          this.StockTableToolbar()
  
          DualScrollTable({
            viewModel: this.viewModel,
            config: this.config
          }).padding({ bottom: $r('sys.float.padding_level24') })
        }
      }
      .title($r('app.string.stock_table_scene_title'))
    }
  }
  ```

#### Vehicle Parameter Table

#### When to Use

In the vehicle model configuration comparison scenario, you need to display the parameter information of multiple vehicle models on the same page. The parameters are grouped (such as basic information, body, and engine), and each parameter corresponds to the values of multiple vehicle models.

The parameter names on the left and the data rows on the right scroll vertically synchronously, and the vehicle model names on the top and the data columns at the bottom scroll horizontally synchronously. The following figure shows the vehicle parameter table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/BNpL-D_cQImTJffb_bPDmw/en-us_image_0000002795404894.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=89E1A9AB43B3D25DEBF9DC78D9D0C058315178236F870950193D6A470F90C046)

#### How to Develop

1. Create CarSpecTableViewModel and load vehicle model data.
  Inherit **BaseTableViewModel** and call the **loadData()** method in the **loadTableData()** method to load the **car.json** data.
  ```
  export default class CarSpecTableViewModel extends BaseTableViewModel {
    /**
     * Load table data
     * Load car spec data from car.json and dynamically generate column headers
     * @param context Application context
     */
    public loadTableData(context: Context): void {
      this.loadData(context, 'car.json');
      this.topListData = [];
      if (this.groupDataArray[0]?.sub[0]?.info?.length > 0) {
        const count: number = this.groupDataArray[0].sub[0].info.length;
        for (let i = 1; i <= count; i++) {
          this.topListData.push($r('app.string.car_model_name', i));
        }
        this.leftTitle = $r('app.string.car_count_title', this.topListData.length);
      }
      this.syncTopListDataSource();
    }
  }
  ```
2. On the vehicle parameter list page, configure the vehicle model table scenario parameters.
  Use **TableSceneConfig** to display the group header (**showGroupHeader**) and top border of the top list (**showTopListTopBorder**), and to hide the bottom border of the top list (**showTopListBottomBorder**).
  Use **layoutConfig** to configure the list layout size. For example, set the table item width (**listItemWidth**) to 155 vp.
  ```
  @ComponentV2
  struct CarSpecTable {
    /**
     * ViewModel instance
     */
    private viewModel: CarSpecTableViewModel = new CarSpecTableViewModel();
    // ...
    /**
     * Table scene configuration
     */
    private config: TableSceneConfig = {
      showGroupHeader: true,
      showTopListTopBorder: true,
      showTopListBottomBorder: false,
      layoutConfig: {
        topListHeight: 80,
        leftListWidth: 100,
        listItemWidth: 155,
        subListHeight: 80,
        groupHeaderHeight: 44
      }
    };
    // ...
  }
  ```
3. Use the DualScrollTable component on the vehicle parameter list page.
  Call the **viewModel.loadTableData()** method in the **aboutToAppear()** method to load data and pass **viewModel** and **config** to the **DualScrollTable** component.
  ```
  @ComponentV2
  struct CarSpecTable {
    /**
     * ViewModel instance
     */
    private viewModel: CarSpecTableViewModel = new CarSpecTableViewModel();
    /**
     * UIAbility context, used to get resources
     */
    private context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    /**
     * Table scene configuration
     */
    private config: TableSceneConfig = {
      // ...
    };
    aboutToAppear(): void {
      this.viewModel.loadTableData(this.context);
    }
  
    build() {
      NavDestination() {
        DualScrollTable({
          viewModel: this.viewModel,
          config: this.config
        })
      }
      .title($r('app.string.car_table_scene_title'))
    }
  }
  ```

#### Performance Detection

In scenarios with a large amount of data, bidirectional scrolling lists are prone to stuttering and frame loss due to the loading of many components. Therefore, performance detection is required after development. You can use the [frame analysis](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-frame) feature of the performance optimization tool DevEco Profile to test the performance.

According to the frame analysis result in this example, the number of stuttering frames is 0, and the scrolling process is smooth without stuttering or frame loss. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/PhoZtRXDTFmAk_4O6L9jDQ/en-us_image_0000002824004867.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3D931AEDD27D78B7C8194ABC98CD8765C37DE8B0947C2A582666570597ECAB3)

#### Sample Code

- Bidirectional Scrolling List Based on List and Scroller
