---
title: "Navigation Architecture"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-architecture
fileName: arkts-navigation-architecture
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Setting Component Navigation and Page Routing > Component Navigation (Navigation) (Recommended)"
updated: "2026-12-02 11:51:23"
---
# Navigation Architecture

The [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component is used to implement redirection between [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination) pages, pass parameters between different **NavDestination** pages, and provide flexible stack navigation to facilitate access to and reuse of different pages.

#### Overall Architecture

The **Navigation** component structure is complex and contains the following key concepts:

- Navigation: root view container. All navigation pages are wrapped by this container and can be displayed in split-view mode. Generally, this component is used as the global root container.
- NavDestination: subpage container. All page routing operations for navigation are performed on NavDestination, including the following areas:
  - Title bar: located at the top of NavDestination, including the back button and title. The default style is provided, but customization is also supported.
  - Menu bar: located at the top of NavDestination and is user-defined. The system provides the default style.
  - Content area: child component of NavDestination. The content is user-defined.
  - Toolbar: located at the bottom of NavDestination and is user-defined. The system provides the default style.
- NavBar: navigation bar, also called the main page, which contains the following:
  - Title bar: located at the top of NavBar, including the back button and title. The system provides the default style and supports customization.
  - Menu bar: located at the top of NavBar. The system provides the default style and also supports customization.
  - Content area: located in the center of NavBar. The content is user-defined.
  - Toolbar: located at the bottom of NavBar. The system provides the default style and also supports customization.
- NavPathStack: navigation controller, which is used to manage the NavDestination page stack. It encapsulates various APIs for controlling page navigation and can be inherited and rewritten. It must be used together with Navigation.

**Figure 1** Overall Navigation architecture

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/vyEO-HjESOmw7H40NE1Qlg/en-us_image_0000002828548857.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=B465966D4CD0AD2794C2442C2D9230FAB800BF152ABEC11A76F05E61D3F30AC4)

In addition, **Navigation** provides the following layout modes:

- Single-column mode
  When the width of the **Navigation** container is less than 600 vp, the single-column mode is recommended. In this mode, when route navigation occurs, the entire page is replaced.
  **Figure 2** Single-column mode
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/B_-TK_J3QAq8cmWb_Y2tMw/en-us_image_0000002828668781.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=58A4415CD191A64763CCAC61ADD583FCC736DB3A7CE7983B336763B11B606C2D)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/aWlaxYC0R9-gOEmJrs4CQA/en-us_image_0000002800268902.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2C74AC35C47840C53E2E3469FEEEE3FA9AE8E142C686DDBB87A890517F520DF)
- Split-view mode
  When the width of the **Navigation** container is greater than or equal to 600 vp, the split-view mode is recommended. In this mode, **Navigation** is divided into two parts: navigation bar (**NavBar**) on the left and subpage (**NavDestination**) on the right. During route navigation, only the right subpage is replaced.
  **Figure 3** Split-view mode
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/bnyQ7MZbS4GXN1Xypx_72A/en-us_image_0000002800108962.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=F083FD55DB84F55041F99BC7635B1445B7BF087D8B10D3536BAC456E9E8129D2)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/7omyWgNdS4meDcCy8N84QA/en-us_image_0000002828548859.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D8FD5B08DAC00281E4C78EF460994A5C5F2538C4B3C6499EB8E9796F560148A)

#### Navigation (Navigation Container)

**Navigation** is the root view container for route navigation. It is usually used as the root container of the router page (that is, custom component decorated by @Entry) for global navigation. Three display modes are supported: Stack (single-column), Split (multi-column), and Auto (adaptive). In Auto mode, the display mode is automatically switched between the Stack and Split modes based on the width of the **Navigation** component.

**Navigation** can be used only to carry route-related features, such as binding the navigation controller object, route switching, split-view display, and custom transition animation control, instead of being used as a display container.

**Navigation** consists of the navigation bar (**NavBar**) and subpage (**NavDestination**). The latter is managed in the stack structure and exists in **NavPathStack**. The navigation bar (**Navbar**) is a child component of **Navigation** and is directly mounted to it. You can hide the navigation bar by setting the [hideNavBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#hidenavbar9) attribute (recommended for single-column applications). The navigation bar does not exist in the page stack.

A subpage is a subtree with **NavDestination** as the root node. It is constructed through [@Builder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder) and then mounted to **Navigation** for display through the stack operation methods provided by **NavPathStack**. For details, see [Subpage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-navdestination).

#### NavDestination (Subpage Container)

**NavDestination** is the root container of the **Navigation** subpage. Each subpage must be wrapped in a **NavDestination**. The subpage is mounted to **Navigation** for display or deleted through the stack operation methods (such as **push** and **pop**) provided by **NavPathStack**.

As the root container of a subpage, **NavDestination** supports universal attributes of common components and page-related attributes, such as the [page lifecycle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#events), [toolbar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#toolbarconfiguration13), [title bar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#title), [menu bar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#menus12), [custom page transition animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#customtransition15), and page-level window attribute control (including landscape/portrait mode, system status bar, and system navigation bar).

#### NavBar (Navigation Bar)

The child node directly loaded in **Navigation** is called a navigation bar (**NavBar**). The **NavBar** is the home page of entire navigation when displayed in single-column mode, while it is a fixed navigation bar in multi-column mode. By default, the navigation bar is displayed on the left. You can also use the [navBarPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navbarposition9) attribute to control it.

You can use [hideNavBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#hidenavbar9) to control the visibility of the navigation bar, and use [navBarWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navbarwidth9) to control the width of the navigation bar in dual-column mode. The navigation bar does not belong to the page stack and does not have the page lifecycle. Therefore, it cannot be controlled by the methods of **NavPathStack**. In addition, [onNavBarStateChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#onnavbarstatechange9) can be used to detect the visibility of the navigation bar, [mode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#mode9) allows you to control the switching between single-column and dual-column modes, and [onNavigationModeChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#onnavigationmodechange11) is used to detect the switching between single-column and dual-column modes.

The content area of the navigation bar can be specified in either of the following ways:

- Method 1: Directly specify the child node of Navigation.

```
@Entry
@Component
struct NavigationDemo {
  @Provide('navPathStack') navPathStack: NavPathStack = new NavPathStack();
  private listArray: Array<string> = ['WLAN', 'Bluetooth', 'Personal Hotspot', 'Connect & Share'];
  context = this.getUIContext().getHostContext();
  build() {
    Column() {
      Navigation(this.navPathStack) {
        // Replace $r('app.string.enterKeyWordsToSearch') with the actual resource file. In this example, the value in the resource file is "Search by keyword."
        TextInput({ placeholder: $r('app.string.enterKeyWordsToSearch') })
          .width('90%')
          .height(40)
          .margin({ bottom: 10 })

        // Define the level-1 navigation view through List.
        List({ space: 12, initialIndex: 0 }) {
          ForEach(this.listArray, (item: string) => {
            ListItem() {
              Row() {
                Row() {
                  Text(`${item.slice(0, 1)}`)
                    .fontColor(Color.White)
                    .fontSize(14)
                    .fontWeight(FontWeight.Bold)
                }
                .width(30)
                .height(30)
                .backgroundColor('#a8a8a8')
                .margin({ right: 20 })
                .borderRadius(20)
                .justifyContent(FlexAlign.Center)

                Column() {
                  Text(item)
                    .fontSize(16)
                    .margin({ bottom: 5 })
                }
                .alignItems(HorizontalAlign.Start)

                Blank()

                Row()
                  .width(12)
                  .height(12)
                  .margin({ right: 15 })
                  .border({
                    width: { top: 2, right: 2 },
                    color: 0xcccccc
                  })
                  .rotate({ angle: 45 })
              }
              .borderRadius(15)
              .shadow({ radius: 100, color: '#ededed' })
              .width('90%')
              .alignItems(VerticalAlign.Center)
              .padding({ left: 15, top: 15, bottom: 15 })
              .backgroundColor(Color.White)
            }
            .width('100%')
            .onClick(() => {
              // Replace $r('app.string.detailsPageParameters') with the string resource file you use. The value in the resource file is "Details page parameters."
              this.navPathStack.pushPathByName(`${item}`,
                // Push the NavDestination page information specified by name onto the stack, with param as the passed parameter.
                this.context!.resourceManager.getStringSync($r('app.string.detailsPageParameters').id));
            })
          }, (item: string): string => item)
        }
        .listDirection(Axis.Vertical)
        .edgeEffect(EdgeEffect.Spring)
        .sticky(StickyStyle.Header)
        .chainAnimation(false)
        .width('100%')
      }
      .width('100%')
      .mode(NavigationMode.Auto)
      // Replace $r('app.string.settings') with the string resource file you use. The value in the resource file is "Settings."
      .title($r('app.string.settings')) // Set the title text.
    }
    .size({ width: '100%', height: '100%' })
    .backgroundColor(0xf4f4f5)
  }
}
```

- Method 2: Since API version 20, specify a NavDestination component as the navigation page (home page). This method requires a routing table. For details, see Routing Table Capability Comparison.

#### NavPathStack (Navigation Controller)

The subpage stack of **Navigation** is stored in **NavPathStack**. Each **Navigation** needs to be bound to a **NavPathStack** object, which is used to control the switching between all subpages in **Navigation**. **NavPathStack** provides many basic route switching methods, such as [pushPath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#pushpath10), [pop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#pop10), and [replacePath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#replacepath11), as well as capabilities such as route interception, transition animation control, and route stack acquisition.

**NavPathStack** also allows you to inherit and overwrite related route operation methods. **NavPathStack** maps to **Navigation** one by one. You can obtain **NavPathStack** through the [onReady](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#onready11) callback of **NavDestination** on each subpage, or maintain a singleton **NavPathStack** globally and obtain and execute routing operations anywhere. (Note that the page switching animation and layout can take effect only in the UI thread and depend on the VSync signal.)

#### Title Bar

The title bar is at the top of the page and displays the page name and operation entries. The **Navigation** component uses the [title](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#title) attribute to set the title content and the [titleMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#titlemode) attribute to set the title bar mode. The **NavDestination** component also supports the [title](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#title) attribute to set the title content.

If the **Navigation** component does not set attributes such as [title](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#title), [titleMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#titlemode), and [menus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#menus), the back button is not displayed even if [hideBackButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#hidebackbutton) is set to **false**.

- Mini mode
  Applicable when the title of a level-1 page does not need to be highlighted.
  **Figure 4** Title bar in Mini mode
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/3qJMnt6qRIqxBJ8kGd5i_A/en-us_image_0000002828668783.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=FDB2418D1E9BD619B538E60057CA7879107A97ACD720F3C87BBE82069895E116)
  ```
  Navigation() {
    // ...
  }
  .titleMode(NavigationTitleMode.Mini)
  ```
- Full mode
  Applicable when the title of a level-1 page needs to be highlighted.
  **Figure 5** Title bar in Full mode
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/xtKrHVYhTo6RPcmGjYBBHw/en-us_image_0000002800268904.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B5B58975B0D3FE1C3B76BAA6C525B77A126BB1125D143CE890A3ED075A795B1)
  ```
  Navigation() {
    // ...
  }
  .titleMode(NavigationTitleMode.Full)
  ```

#### Menu Bar

The menu bar is located at the top of the component. You can set the menu bar of **Navigation** using the [menus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#menus) attribute, which supports two parameter types: Array<[NavigationMenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationmenuitem)> and [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8). When the Array<[NavigationMenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationmenuitem)> type is used, a maximum of three icons can be displayed in portrait mode, and a maximum of five icons can be displayed in landscape mode. The extra icons are placed in the automatically generated **More** menu. The [menus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#menus12) attribute can be used to set the menu bar for **NavDestination** as well.

**Figure 6** Menu bar with three icons

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/RJwuY0tQSBSTfqfVarK7sA/en-us_image_0000002800108964.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3D08B8BB92021EB53325D5AFCFB49EF66DB3423F43599644136A1C30E4CF72E)

```
let menuItem: NavigationMenuItem  = {
  'value': 'func',
  'icon': 'ets/pages/navigation/template1/image/ic_public_add.svg',
  'action': () => {}
};
// ...
      Navigation(this.navPathStack) {
        // ...
      }
      .menus([menuItem, menuItem, menuItem])
```

You can also reference images in the **resources** folder.

```
let menuItem: NavigationMenuItem  = {
  'value': 'func',
  'icon': 'resources/base/media/ic_public_add.svg',
  'action': () => {}
};
// ...
      Navigation(this.navPathStack) {
        // ...
      }
      .menus([menuItem, menuItem, menuItem])
```

**Figure 7** Menu bar with four icons

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/2C_kI3HNSCWRGYcfUZQgcA/en-us_image_0000002828548861.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EBF673D7245947916D3E813B6FB412B9C7ED3DF4C5B31DA5976D871FBAE8478)

In portrait mode, a maximum of three buttons can be displayed on the menu bar. If there are more than three buttons, the extra buttons are collapsed.

```
let menuItem: NavigationMenuItem  = {
  'value': 'func',
  'icon': 'ets/pages/navigation/template1/image/ic_public_add.svg',
  'action': () => {}
};
// ...
      Navigation(this.navPathStack) {
        // ...
      }
      // In portrait mode, the menu bar shows a maximum of three icons, with any additional icons placed under an automatically generated More icon.
      .menus([menuItem, menuItem, menuItem, menuItem])
```

#### Toolbar

The toolbar is located at the bottom of the component. You can set the toolbar of **Navigation** using the [toolbarConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#toolbarconfiguration10) attribute. Similarly, you can use the [toolbarConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#toolbarconfiguration13) attribute to set the toolbar of **NavDestination**.

**Figure 8** Toolbar

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/ctJcrTRqQf640Ss_DP3K5w/en-us_image_0000002828668785.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=55799B7CC5EAA3E53313DF02CAEE656AF9380BF4B074911F4C133BCE4D1E58C2)

```
let toolTmp: ToolbarItem = {
  'value': 'func',
  'icon': 'ets/pages/navigation/template1/image/ic_public_highlights.svg',
  'action': () => {}
};
let toolBar: ToolbarItem[] = [toolTmp,toolTmp,toolTmp];
// ...
      Navigation(this.navPathStack) {
        // ...
      }
      .toolbarConfiguration(toolBar)
```
