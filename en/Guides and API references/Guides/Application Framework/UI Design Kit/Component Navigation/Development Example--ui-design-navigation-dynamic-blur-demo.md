---
title: "Development Example"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-navigation-dynamic-blur-demo
fileName: ui-design-navigation-dynamic-blur-demo
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Component Navigation"
updated: "2026-12-02 11:50:06"
---
# Development Example

1. Create a level-1 navigation on the home page. This is applicable to the scenario where a main page with a navigation structure needs to be constructed to support dynamic title bar style switching and page redirection. Call the **titleBar** API to configure the content and style of the navigation bar, including the title, menu items, and back button. Then implement navigation to level-2 pages through pushPath routing.
  ```
  // Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, refer to the "Modules to Import" section of the HdsNavigation reference document.
  import { HdsNavigation, ScrollEffectType, HdsNavigationTitleMode, HdsNavigationAttribute } from '@kit.UIDesignKit';
  
  @Entry
  @Component
  struct Index {
    private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20];
    @Provide('pageInfos') pageInfos: NavPathStack = new NavPathStack();
    scroller: Scroller = new Scroller();
  
    build() {
      HdsNavigation(this.pageInfos) { // Create the **HdsNavigation** component.
        Stack() {
          Button('pushPath', { stateEffect: true, type: ButtonType.Capsule })
            .width('80%')
            .height(40)
            .margin({ top: '5%', right: '50vp', left: '50vp' })
            .onClick(() => {
              this.pageInfos.pushPath({ name: 'pageOne' });
            })
        }
        .zIndex(5)
  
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
        // Set the title bar of the **HdsNavigation** component.
        enableComponentSafeArea: true, // Set the title bar as a component-level safe area so that the content area can avoid the title bar.
        style: {
          // Set the style for the title bar of the **HdsNavigation** component.
          // Set the dynamic blur style of the title bar to common blur.
          scrollEffectOpts: {
            enableScrollEffect: true,
            scrollEffectType: ScrollEffectType.COMMON_BLUR,
          },
        },
        content: {
          // Set the title bar content for the **HdsNavigation** component.
          title: {
            // Set the title of the title bar for the **HdsNavigation** component.
            mainTitle: 'MainTitle',
          },
          menu: {
            // Set the menu items for the title bar of the **HdsNavigation** component.
            value: [{
              // Set the first menu item.
              content: {
                label: 'menu1',
                icon: $r('sys.symbol.ohos_wifi'),
                isEnabled: true
              },
              badge: {
                count: 1
              }
            }, {
              // Set the second menu item.
              content: {
                label: 'menu2',
                icon: $r('sys.symbol.ohos_lock'),
                isEnabled: true,
                action: () => {
                  console.info(`HDS_NAV HELLO 2`);
                }
              }
            }, {
              // Set the third menu item.
              content: {
                label: 'menu3',
                icon: $r('sys.symbol.speaker_plus'),
              }
            }, {
              content: {
                // Set the fourth menu item.
                label: 'menu4',
                icon: $r('sys.symbol.ohos_star'),
              }
            }]
          },
        }
      })
      .titleMode(HdsNavigationTitleMode.MINI)
      .hideBackButton(true)
      .bindToScrollable([this.scroller]) // Bind the navigation component to the scrollable container component.
    }
  }
  ```
2. Create a level-2 navigation component on the **PageOne** page. Call the **titleBar** API to adapt the title bar of the **HdsNavDestination** component to the HarmonyOS style and configure the title bar content. The following uses NavPathStack routing as an example.
  ```
  // PageOne.ets
  // Import required modules.
  // Starting from version 6.0.2(22), you do not need to manually import HdsNavDestinationAttribute. For details, refer to the "Modules to Import" section of the HdsNavDestination reference document.
  import { HdsNavDestination, HdsNavDestinationAttribute } from '@kit.UIDesignKit';
  
  @Builder
  export function PageOneBuilder() {
    PageOne()
  }
  
  @Component
  export struct PageOne {
    @Consume('pageInfos') pageInfos: NavPathStack;
    private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20];
    scroller: Scroller = new Scroller();
    listScroller: Scroller = new Scroller();
  
    build() {
      HdsNavDestination() { // Create the **HdsNavDestination** component.
        Scroll(this.scroller) { // Set a scrollable container component in the content area to implement a dynamic title bar blur effect that synchronizes with content scrolling.
          Column() {
            Button('pushPath', { stateEffect: true, type: ButtonType.Capsule })
              .width('80%')
              .height(40)
              .margin({
                top: '5%',
                right: '50vp',
                left: '50vp',
                bottom: '5%'
              })
              .onClick(() => {
                this.pageInfos.pushPath({ name: 'pageTwo' }); // Push the **HdsNavDestination** page specified by name to the stack.
              })
            Button('popToName', { stateEffect: true, type: ButtonType.Capsule })
              .width('80%')
              .height(40)
              .margin(20)
              .onClick(() => {
                this.pageInfos.popToName('pageTwo'); // Pop the first **HdsNavDestination** page that matches the value of name to the top of the routing stack.
              })
            Button('popToIndex', { stateEffect: true, type: ButtonType.Capsule })
              .width('80%')
              .height(40)
              .margin(20)
              .onClick(() => {
                this.pageInfos.popToIndex(1); // Return the routing stack to the **HdsNavDestination** page that matches the value of index.
              })
            Button('moveIndexToTop', { stateEffect: true, type: ButtonType.Capsule })
              .width('80%')
              .height(40)
              .margin(20)
              .onClick(() => {
                this.pageInfos.moveIndexToTop(1); // Move to the top of the routing stack the **HdsNavDestination** that matches the value of index.
              })
            Button('clear', { stateEffect: true, type: ButtonType.Capsule })
              .width('80%')
              .height(40)
              .margin(20)
              .onClick(() => {
                this.pageInfos.clear(); // Clear the routing stack.
              })
            List({ space: 12, initialIndex: 0 }) {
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
                .borderRadius(24)
              }, (item: number) => item.toString())
            }
            .edgeEffect(EdgeEffect.None)
            .scrollBar(BarState.Off)
            .width('100%')
            .height('100%')
            .cachedCount(3, true) // Set the number of preloaded ListItem/ListItemGroup components in the list. The list does not disappear when it is displayed below the title bar.
            .clip(false) // Do not clip the area of child components that extend beyond the current component's bounds, so that the content area can be displayed below the title bar.
            .nestedScroll({ scrollForward: NestedScrollMode.PARENT_FIRST, scrollBackward: NestedScrollMode.PARENT_FIRST })
          }
        }
        .edgeEffect(EdgeEffect.Spring)
        .scrollBar(BarState.Off)
        .margin({ left: 16, right: 16 })
        .clip(false) // Do not clip the area of child components that extend beyond the current component's bounds, so that the content area can be displayed below the title bar.
      }
      .titleBar({
        enableComponentSafeArea: true, // Set the title bar as a component-level safe area so that the content area can avoid the title bar.
        content: {
          // Set the content area settings of the title bar.
          title: {
            // Set the title of the title bar.
            mainTitle: 'PageOne',
          },
          // Define the back button settings of the title bar.
          backIcon: {
            label: 'backIcon', // Accessibility text
            componentId: 'backIconId', // ID of the back button
          },
          menu: {
            // Set the menu items of the title bar.
            value: [{
              // Set the first menu item.
              content: {
                label: 'menu1',
                icon: $r('sys.symbol.ohos_star'),
              }
            }, {
              // Set the second menu item.
              content: {
                label: 'menu2',
                icon: $r('sys.symbol.ohos_circle'),
              },
              badge: {
                value: '66'
              }
            }]
          },
        }
      })
      .bindToNestedScrollable([{ parent: this.scroller, child: this.listScroller }]) // Bind the navigation component to the scrollable container component.
    }
  }
  ```
3. Create a level-2 navigation component on the **PageTwo** page.
  ```
  // PageTwo.ets
  // Import required modules.
  // Starting from version 6.0.2(22), you do not need to manually import HdsNavDestinationAttribute. For details, refer to the "Modules to Import" section of the HdsNavDestination reference document.
  import { HdsNavDestination, HdsNavDestinationAttribute } from '@kit.UIDesignKit';
  
  @Builder
  export function PageTwoBuilder() {
    PageTwo()
  }
  
  @Component
  export struct PageTwo {
    @Consume('pageInfos') pageInfos: NavPathStack;
    private stack: NavPathStack | null = null;
    private name: string = '';
    scroller: Scroller = new Scroller();
  
    build() {
      HdsNavDestination() { // Create the **HdsNavDestination** component.
        Scroll(this.scroller) { // Set the content area of the **HdsNavDestination** component.
          Button('pushPathByName', { stateEffect: true, type: ButtonType.Capsule })
            .width('80%')
            .height(40)
            .margin(20)
            .onClick(() => {
              this.pageInfos.pushPathByName('pageOne', null) // Push the **HdsNavDestination** page information identified by name onto the navigation stack.
            })
        }
        .align(Alignment.Top)
        .clip(false) // Do not clip the area of child components that extend beyond the current component's bounds, so that the content area can be displayed below the title bar.
        .width('100%')
        .height('100%')
        .edgeEffect(EdgeEffect.Spring, { alwaysEnabled: true })
      }
      .titleBar({
        enableComponentSafeArea: true, // Set the title bar as a component-level safe area so that the content area can avoid the title bar.
        // Set the title bar of the **HdsNavDestination** component.
        content: {
          title: {
            mainTitle: 'PageTwo'
          },
          menu: {
            value: [{
              content: {
                label: 'menu1',
                icon: $r('sys.symbol.trunk'),
              }
            }]
          },
        },
      })
      .bindToScrollable([this.scroller]) // Bind the navigation component to the scrollable container component.
      .onReady((ctx: NavDestinationContext) => {
        // The passed **NavPathInfo** and the owning **NavPathStack** objects can be obtained for **NavDestination**.
        try {
          this.name = ctx?.pathInfo?.name;
          this.stack = ctx.pathStack;
        } catch (e) {
          console.error(`testTag onReady catch exception code: ${e.code}, message: ${e.message}`);
        }
      })
    }
  }
  ```
4. Add configurations to the **module** selection of the **entry/src/main/module.json5** configuration file of the project for page navigation.
  ```
  "routerMap": "$profile:route_map"
  ```
5. Add the **route_map.json** file to the **entry/src/main/resources/base/profile** directory of the project.
  ```
  {
    "routerMap": [
      {
        "name": "pageOne",
        "pageSourceFile": "src/main/ets/pages/PageOne.ets",
        "buildFunction": "PageOneBuilder",
        "data": {
          "description": "this is pageOne"
        }
      },
      {
        "name": "pageTwo",
        "pageSourceFile": "src/main/ets/pages/PageTwo.ets",
        "buildFunction": "PageTwoBuilder"
      }
    ]
  }
  ```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/lI6iAwA5R3-pkac3j-Hc3w/en-us_image_0000002828669575.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA323187B387BE37806D7857475A6FD2CFC3CCF3AAE2F28D6517D7441E98AF7C)
