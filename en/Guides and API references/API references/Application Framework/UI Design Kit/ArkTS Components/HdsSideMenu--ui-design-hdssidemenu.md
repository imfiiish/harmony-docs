---
title: "HdsSideMenu"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdssidemenu
fileName: ui-design-hdssidemenu
lang: en
section: "Guides and API references > API references > Application Framework > UI Design Kit > ArkTS Components"
updated: "2026-12-02 11:55:42"
---
# HdsSideMenu

This module allows menu bar style configuration for you to set a two-level menu for the sidebar and display the number of new messages for each menu item.

**Start version**: 6.0.0(20)

#### Modules to Import

```
import { HdsSideMenu, HdsSideMenuMainItem, HdsSideMenuSubItem, HdsSideMenuBadgeParam} from '@kit.UIDesignKit';
```

#### API

HdsSideMenu({items?: HdsSideMenuMainItem[], selectedIndex: number, $selectedIndex?: OnSelectedIndexChange, maxItemTextLines?: number})

Defines the sidebar menu component information.

**Decorator type**: @ComponentV2

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

| Parameter | Type | Mandatory | Decorator Type | Description |
| --- | --- | --- | --- | --- |
| items | [HdsSideMenuMainItem](#hdssidemenumainitem)[] | No | @Param | Array of level-1 menu items. Up to five items are supported. |
| selectedIndex | number | Yes | @Param @Require | Menu item that is selected. The value must be an integer greater than or equal to **-1**. The value **-1** indicates that no menu item is currently selected from the side menu. |
| $selectedIndex | [OnSelectedIndexChange](#onselectedindexchange) | No | @Event | Binds **selectedIndex** bidirectionally. |
| maxItemTextLines | number | No | @Param | Maximum number of text lines of a menu item. The default value is **1**. The value is an integer in the range (0, +∞). |

#### build

build(): void

Default constructor of a struct. This method cannot be directly called.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

#### HdsSideMenuMainItem

Defines the level-1 menu of the **HdsSideMenu** component.

**Decorator type**: @ObservedV2

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

#### constructor

constructor(param: HdsSideMenuMainItemParam)

Constructor for **HdsSideMenuMainItem**.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| param | [HdsSideMenuMainItemParam](#hdssidemenumainitemparam) | Yes | Level-1 menu parameters of the **HdsSideMenu** component. |

#### getSideMenuSubItem

getSideMenuSubItem(): HdsSideMenuSubItem[]

Obtains the array of level-2 menu item objects under the currently selected level-1 menu item from the level-1 menu item object.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

**Returns:**

| Type | Description |
| --- | --- |
| [HdsSideMenuSubItem](#hdssidemenusubitem)[] | Array of level-2 menu item objects under the currently selected level-1 menu item. |

#### updateBadge

updateBadge(badge?: HdsSideMenuBadgeParam): HdsSideMenuMainItem

Updates the badge icon attribute for a level-1 menu item.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| badge | [HdsSideMenuBadgeParam](#hdssidemenubadgeparam) | No | Menu icon settings of the **HdsSideMenu** component, including the reminder badge. |

**Returns:**

| Type | Description |
| --- | --- |
| [HdsSideMenuMainItem](#hdssidemenumainitem) | Level-1 menu object under the current menu. |

#### HdsSideMenuSubItem

Defines the level-2 menu of the **HdsSideMenu** component.

**Decorator type**: @ObservedV2

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

#### constructor

constructor(param: HdsSideMenuSubItemParam)

Constructor for **HdsSideMenuSubItem**.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| param | [HdsSideMenuSubItemParam](#hdssidemenusubitemparam) | Yes | Level-2 menu parameters of the **HdsSideMenu** component. |

#### updateBadge

updateBadge(badge?: HdsSideMenuBadgeParam): HdsSideMenuSubItem

Updates the badge icon attribute for a level-2 menu item.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| badge | [HdsSideMenuBadgeParam](#hdssidemenubadgeparam) | No | Menu icon settings of the **HdsSideMenu** component, including the reminder badge. |

**Returns:**

| Type | Description |
| --- | --- |
| [HdsSideMenuSubItem](#hdssidemenusubitem) | Level-2 menu object under the currently selected level-1 menu item. |

#### HdsSideMenuBadgeParam

Menu icon settings of the **HdsSideMenu** component, including the reminder badge.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| count | number | No | Yes | Message count displayed on the message reminder badge. If the value is 0, no badge is displayed. If the value is **1**, a dot (·) is displayed. If the value is greater than 99, **99+** is displayed. This parameter cannot be set to a negative value. The default value is **0**. |
| value | string | No | Yes | Text message. A long text will be displayed in multiple lines. Default value: **""** |

#### HdsSideMenuBaseItemParam

Provides the basic class for the **HdsSideMenu** component.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| itemId | string | No | Yes | Menu item ID. Default value: **""** |
| label | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Text displayed for a menu item. |
| action | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | No | Yes | Triggered when a menu item is tapped. |

#### HdsSideMenuMainItemParam

Inherits from [HdsSideMenuBaseItemParam](#hdssidemenubaseitemparam) and defines level-1 menu parameters of the **HdsSideMenu** component.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| icon | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Icon of a level-1 menu item. This parameter takes precedence over **symbol**. |
| symbol | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | Level-1 menu item icon. |
| hdsSideMenuSubItem | [HdsSideMenuSubItem](#hdssidemenusubitem)[] | No | Yes | Array of the level-2 menu items under the level-1 menu item. Up to five level-2 menu items are supported. |
| badge | [HdsSideMenuBadgeParam](#hdssidemenubadgeparam) | No | Yes | Reminder badge information for menu items under a level-1 menu item. |

#### HdsSideMenuSubItemParam

Inherits from [HdsSideMenuBaseItemParam](#hdssidemenubaseitemparam) and defines level-2 menu parameters of the **HdsSideMenu** component.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| badge | [HdsSideMenuBadgeParam](#hdssidemenubadgeparam) | No | Yes | Reminder badge information for level-2 menu items. |

#### Events

#### OnSelectedIndexChange

type OnSelectedIndexChange = (selectedIndex: number) => void

Triggered when **selectedIndex** of **HdsSideMenu** changes.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| selectedIndex | number | Yes | Sequence number of the selected menu item. |

#### Example

The following is a menu bar style configuration example of the **HdsSideMenu** component:

```
import { HdsSideMenu, HdsSideMenuMainItem,  HdsSideBar } from '@kit.UIDesignKit';
import { SymbolGlyphModifier } from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  @Local isShowSidebar: boolean = true;
  @Local selectedIndex: number = 1;
  listOptionsDefault?: HdsSideMenuMainItem[] = [
    new HdsSideMenuMainItem({
      symbol: new SymbolGlyphModifier($r('sys.symbol.doc_plaintext')),
      label: 'All notes',
    }),
    new HdsSideMenuMainItem({
      symbol: new SymbolGlyphModifier($r('sys.symbol.star')),
      label: 'Favorites',
    }),
    new HdsSideMenuMainItem({
      symbol: new SymbolGlyphModifier($r('sys.symbol.lock')),
      label: 'Locked',
    }),
    new HdsSideMenuMainItem({
      symbol: new SymbolGlyphModifier($r('sys.symbol.trash')),
      label: 'Recently deleted',
    }),
    new HdsSideMenuMainItem({
      label: 'Folders',
    }),
  ]

  @Builder
  SideBarPanelBuilder() {
    Column() {
      HdsSideMenu({
        items: this.listOptionsDefault,
        selectedIndex: this.selectedIndex,
        $selectedIndex: (selectedIndex: number) => {
          this.selectedIndex = selectedIndex;
        },
      })
    }
    .width('100%')
    .height('100%')
    .margin(40)
  }

  @Builder
  ContentPanelBuilder() {
    Column() {
      Image($r('sys.media.ohos_ic_public_albums'))
        .width('120vp')
        .height('120vp')
    }
    .margin({ top: 250 })
  }

  @BuilderParam contentBuilder: () => void = this.ContentPanelBuilder
  @BuilderParam sideBarBuilder: () => void = this.SideBarPanelBuilder

  @Builder
  build() {
    Stack({ alignContent: Alignment.TopStart }) {
      Button() {
        SymbolGlyph(this.isShowSidebar ? $r('sys.symbol.open_sidebar') : $r('sys.symbol.close_sidebar'))
          .fontWeight(FontWeight.Normal)
          .fontSize($r('sys.float.ohos_id_text_size_headline7'))
          .fontColor([$r('sys.color.ohos_id_color_titlebar_icon')])
          .hitTestBehavior(HitTestMode.None)
      }
      .id('side_bar_button')
      .backgroundColor($r('sys.color.ohos_id_color_button_normal'))
      .height(30)
      .width(30)
      .onClick(() => {
        this.isShowSidebar = !this.isShowSidebar;
      })
      .zIndex(1)
      .margin({ top: 10, left: 10 })

      HdsSideBar({
        sideBarPanelBuilder: (): void => {
          this.sideBarBuilder()
        },
        contentPanelBuilder: (): void => {
          this.contentBuilder()
        },
        isShowSideBar: this.isShowSidebar,
        $isShowSideBar: (isShowSidebar: boolean) => {
          this.isShowSidebar = !isShowSidebar
        },
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/mu-SJm0xTVKHZt9bXfqlqQ/en-us_image_0000002828671815.png?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=62D84B820938729C7E77C6DB1490616E3D13A674DF2D0453936826AFE8B0D833)
