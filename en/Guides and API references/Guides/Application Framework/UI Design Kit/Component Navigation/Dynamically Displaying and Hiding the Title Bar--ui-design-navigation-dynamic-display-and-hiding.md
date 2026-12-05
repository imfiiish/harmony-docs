---
title: "Dynamically Displaying and Hiding the Title Bar"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-navigation-dynamic-display-and-hiding
fileName: ui-design-navigation-dynamic-display-and-hiding
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Component Navigation"
updated: "2026-12-02 11:50:01"
---
# Dynamically Displaying and Hiding the Title Bar

#### Use Case

The navigation component supports dynamically displaying and hiding the title bar since version 6.0.0(20).

It is used to automatically display or hide the title bar under specific conditions and is applicable to application UIs that need to save screen space. If you want to dynamically hide the title bar, set the [dynamicHideTitleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#dynamichidetitlebar) attribute. You can set the status bar to be hidden only when the title bar is set to dynamically hide. When the status bar is hidden, the content area of the status bar is transparent, and the status bar area is not blurred. The status bar can be hidden only after the title bar area is hidden.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/ammkia4TQaiIXdas0xO6XQ/en-us_image_0000002828669573.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=74BB5983A46EDB3466E9D092C0F7888FBDDA5AEE75B0990548A7E808AB27EF21)

#### Development Procedure

1. Import required modules.
  ```
  // Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, refer to the "Modules to Import" section of the HdsNavigation reference document.
  import { HdsNavigation, BottomBuilderShowType, HideMode, HdsNavigationAttribute, HdsNavigationTitleMode } from '@kit.UIDesignKit';
  ```
2. Create a level-1 navigation component and set the **dynamicHideTitleBar** attribute to configure the hiding of the status bar, title area, and **bottomBuilder**.
  ```
  @Entry
  @Component
  struct Index {
    scroller: Scroller = new Scroller();
    private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20];
  
    @Builder
    bottomBuilder() {
      Column() {
        Search({ placeholder: 'Search' })
          .height(40)
          .placeholderColor($r('sys.color.font_primary'))
          .margin({ left: 16, right: 16 })
      }
      .width('100%')
    }
  
    build() {
      HdsNavigation() { // Create the **HdsNavigation** component.
        List({ space: 12, initialIndex: 0, scroller: this.scroller }) {
          ForEach(this.arr, (item: number) => {
            ListItem() {
              Column() {
                Row({ space: 8 }) {
                  Button() {
                    SymbolGlyph($r('sys.symbol.wifi'))
                      .fontColor([$r('sys.color.icon_on_primary')])
                      .fontSize(24)
                  }
                  .width(35)
                  .height(35)
  
                  Text('list_' + item)
                    .width('100%')
                    .height(72)
                    .fontSize(16)
                    .fontWeight(500)
                }
  
                Divider().margin({ left: 40 })
              }
            }
            .height(56)
          }, (item: number) => item.toString())
        }
        .margin({ left: 16, right: 16 })
        .clip(false) // Do not clip the area of child components that extend beyond the current component's bounds, so that the content area can be displayed below the title bar.
        .cachedCount(3, true) // Set the number of preloaded ListItem/ListItemGroup components in the list. The list does not disappear when it is displayed below the title bar.
        .scrollBar(BarState.Off)
        .edgeEffect(EdgeEffect.Spring, { alwaysEnabled: true })
      }
      .titleBar({
        content: {
          title: { mainTitle: 'MainTitle' },
          // Set the **bottomBuilder** area below the title bar, including the height and display type.
          bottomBuilder: {
            builder: (): void => this.bottomBuilder(),
            height: 56,
            showType: BottomBuilderShowType.DIRECTLY_SHOW
          }
        },
        enableComponentSafeArea: true // Set the title bar as a component-level safe area so that the content area can avoid the title bar.
      })
      .bindToScrollable([this.scroller]) // Bind the navigation component to the scrollable container component.
      .titleMode(HdsNavigationTitleMode.MINI)
      .hideBackButton(true)
      // Configure the dynamic display/hiding settings of the title bar, including whether to hide the title area, **bottomBuilder** area, and status bar area dynamically, hiding type, and minimum scrolling distance needed for the hiding to activate.
      .dynamicHideTitleBar({
        hideTitleArea: true,
        hideBottomBuilder: true,
        hideStatusBar: false,
        mode: HideMode.SCROLL_UP_TO,
        hideOffset: 10
      })
    }
  }
  ```
