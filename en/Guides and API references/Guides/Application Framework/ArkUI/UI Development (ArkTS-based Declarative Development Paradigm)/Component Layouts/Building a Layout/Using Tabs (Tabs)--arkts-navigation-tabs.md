---
title: "Using Tabs (Tabs)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-tabs
fileName: arkts-navigation-tabs
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Component Layouts > Building a Layout"
updated: "2026-12-02 11:52:08"
---
# Using Tabs (Tabs)

#### Overview

In daily development, you may often encounter scenarios where the **Tabs** component is used for navigation, including multi-level nested **Tabs**, **Tabs** style customization, **Tabs** data loading, and dynamically updated **Tabs**.

When there is a large amount of page information, to enable the user to focus on the currently displayed content, the page content needs to be classified to improve the page space utilization. The[Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) component can quickly switch between views on a page, improving information search efficiency and reducing the amount of information that users receive at a time. To help you gain a more intuitive and comprehensive understanding of the **Tabs** component, this topic integrates these scenarios into a concrete example of an app home page. It demonstrates various functionalities of the **Tabs** component and their collaborative effects, as well as interactions with other components or data.

This topic describes the following aspects:

- Layout
- Tabs Layout and Style
- Tabs Swiping
- Tabs Loading and Updating
- Tabs Transition Animation

#### Layout

The page of the **Tabs** component consists of two parts: [TabContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent) and [TabBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#tabbar). **TabContent** is the content page, and **TabBar** is the navigation tab bar. The following figure shows the page structure. The layout varies according to the navigation type. In bottom navigation, top navigation, and side navigation, the navigation tab bar is located at the bottom, top, and edge, respectively.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/lscK3pf0T5CNewi499PDXw/en-us_image_0000002800109040.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=A666BE761006E97937CF5B3C3F9064D19B8FE5D43E21B6DB6B59E558A7C433E6)

- The **TabContent** component does not support setting of the common width attribute. By default, its width is the same as that of the parent **Tabs** component.
- The **TabContent** component does not support setting of the common height attribute. Its height is determined by the height of the parent **Tabs** component and the **TabBar** component.

The **Tabs** component uses braces to enclose the **TabContent** component. As shown in the figure, the **TabContent** component displays the corresponding content page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/ddzsCzIORc28FhIguvqNdQ/en-us_image_0000002828548937.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=55A0593AB29CD57B000947341F5865CE8488E03D6B3BADD7592E49E9E9683FF6)

Each **TabContent** component should be mapped to a tab page, which can be configured through the **tabBar** attribute. The following is an example.

```
TabContent() {
  // The value in the app.string.homepage_content resource file is "Home tab content."
  Text($r('app.string.homepage_content'))
    .fontSize(30)
}
// The value in the app.string.homepage resource file is "Home."
.tabBar($r('app.string.homepage'))
```

When setting multiple **TabContent** components, place them in sequence in the **Tabs** component.

```
Tabs() {
  TabContent() {
    // The value in the app.string.homepage_content resource file is "Home tab content."
    Text($r('app.string.homepage_content'))
      .fontSize(30)
  }
  // The value in the app.string.homepage resource file is "Home."
  .tabBar($r('app.string.homepage'))

  TabContent() {
    // The value in the app.string.recommend_content resource file is "Recommended tab content."
    Text($r('app.string.recommend_content'))
      .fontSize(30)
  }
  // The value in the app.string.recommend resource file is "Recommended."
  .tabBar($r('app.string.recommend'))

  TabContent() {
    // The value in the app.string.discover_content resource file is "Discover tab content."
    Text($r('app.string.discover_content'))
      .fontSize(30)
  }
  // The value in the app.string.discover resource file is "Discover."
  .tabBar($r('app.string.discover'))

  TabContent() {
    // The value in the app.string.mine_content resource file is "Me tab content."
    Text($r('app.string.mine_content'))
      .fontSize(30)
  }
  // The value in the app.string.mine resource file is "Me."
  .tabBar($r('app.string.mine'))
}
```

#### Bottom navigation

Bottom navigation is the most common navigation mode in applications. The bottom navigation bar is located at the bottom of the level-1 page of the application. It enables the user to quickly have a picture of the feature categories the moment they open the application. In addition, it facilitates one-hand operations of the user. Bottom navigation generally exists as a main navigation form of an application, in that it provides convenient access to primary destinations anywhere in the application.

**Figure 3** Bottom navigation bar

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/4EdHWZRZSK6snAmr18D48A/en-us_image_0000002828668861.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=8574620F1991320909F2BAA6B5059D82D25E842AE740243D7A6DC770A49CF02E)

The [barPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#tabsoptions15) attribute of **Tabs** is used to set the position of the navigation bar. By default, **barPosition** is set to **BarPosition.Start**, which means that the navigation bar is located on the top. To display the navigation bar at the bottom, set **barPosition** to **BarPosition.End**.

```
Tabs({ barPosition: BarPosition.End }) {
  // TabContent: Home, Discover, Recommended, and Me
  // ···
}
```

You can customize the appearance of the bottom navigation bar by setting the [BottomTabBarStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#bottomtabbarstyle9) attribute of **TabContent**. For details, see [Example 8: Using Symbol Icons for Bottom Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#example-8-using-symbol-icons-for-bottom-tabs).

#### Top Navigation

Top navigation comes in handy when there are many content categories and users need to frequently switch between them. It is usually a further subdivision of the categories in the bottom navigation bar. For example, a theme application may provide a top navigation bar that classifies themes into image, video, and font.

**Figure 4** Top navigation bar

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/G_JEGypLRwODAUgY7gJONw/en-us_image_0000002800268982.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A6486B892BDCB4E9C6E637FBF4DF8DC19BDABF7C11CEF69B5CD2B19FE3F8277)

```
Tabs({ barPosition: BarPosition.Start }) {
  // TabContent: Following, Video, Game, Digital, Technology, Sports, Movie
  // ···
}
```

#### Side Navigation

Side navigation is seldom used in applications. It is more applicable to landscape screens. Because the natural eye movement pattern is from left to right, the side navigation bar is located on the left side by default.

**Figure 5** Side navigation bar

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/IBllT8atRPqkgTRUj5wy1w/en-us_image_0000002800109042.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F6E35AB6DEF54BA8E721574D7472FDD2B19C55BDCF964B851B3A88606C89BF7)

To implement the side navigation bar, set the [vertical](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#vertical) attribute of the **Tabs** component to **true**. By default, **vertical** is set to **false**, indicating that the content page and navigation bar are aligned vertically.

```
  Tabs({ barPosition: BarPosition.Start }) {
    // TabContent: Home, Discover, Recommended, and Me
    // ···
  }
// ···
  .vertical(true)
  .barWidth(100)
  .barHeight(200)
```

- When the **vertical** attribute is set to **false**, the tab bar takes up the whole screen width by default. Set [barWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barwidth) to a proper value.
- When the **vertical** attribute is set to **true**, the tab bar takes up the actual content height by default. Set [barHeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barheight) to a proper value.

#### Tabs Layout and Style

In app scenarios involving the **Tabs** component, you often need to customize the layout and styling of **Tabs**. This topic introduces several common layout and styling features provided by the **Tabs** component.

#### Tab Alignment

When the number of tabs is insufficient to fill the screen width or height, or when doing so compromises UI aesthetics, the **Tabs** component provides APIs to customize the alignment of tabs within the navigation bar. For example, in a secondary navigation context with few tabs, left-aligned tab layout may be appropriate.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/mW8sNmydTyiuunPlG4bRkA/en-us_image_0000002828548939.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBB39D7B1204B3943DC071CB0D22D90B1DB4CA23B16418BDD46EED4F61F517FE)

**How to implement**

You can set the **align** parameter of the **tabBar** by using the [barModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#tabsoptions15) attribute to implement tab alignment. Similar to text alignment, tabs can be aligned to the center, top, bottom, left, or right through customization.

- These settings only take effect when barMode of the TabBar component is set to BarMode.Scrollable. In addition, you can set a series of common attributes using the barModifier parameter. For details, see TabsOptions.
- Top and bottom alignment modes are only effective in sidebar navigation. To control the distance between tabs and the top edge in top or bottom navigation bars, use the padding property via barModifier to maintain specific spacing between the tabs and the top of TabBar.

**How to develop**

Define the **tabBarModifier** property, use it as a parameter to construct **Tabs**, and set the alignment mode using **tabBarModifier**.

```
@Component
export default struct InTabsComponent {
  // ...
  @State tabBarModifier: CommonModifier = new CommonModifier();
  // ...
  async aboutToAppear() {
    // ...
    this.tabBarModifier.margin({ right: 56 }).align(Alignment.Start);
    // ...
  }
  // ...
  build() {
    // ...
            Tabs({
              // ...
              barModifier: this.tabBarModifier
            }) {
              // ...
            }
            // ...
  }
}
```

#### Tab Style Customization

For bottom navigation bars, typically used to distinguish between functional sections of an app's main page, developers often customize the tab style to enhance the user experience. By using the APIs provided by the **Tabs** component, you can customize tabs into a combination of icons and text titles, with distinct visual styles for selected and unselected states.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/IqA8ibuyRhu8KYzMkEbZEg/en-us_image_0000002828668863.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D0DFA1B920117C5404D8DBF82D4D95D4235DCC7443EA961BBF7074B501AA5FA)

**How to implement**

The [tabBar()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#tabbar) method of the **Tabs** component accepts parameters of the union type. You can pass the UI builder function decorated with @Builder as a parameter to customize the style of the tab bar. Therefore, you can define a UI builder function tabBuilder() and pass it to the [tabBar()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#tabbar) method as a parameter. Since selected and unselected tabs require different styles, a numeric variable **currentIndex**, decorated with @State, should be defined. This variable is used within the **tabBuilder()** function to determine whether a tab is currently selected. When **currentIndex** changes, it triggers a style update to **TabBar**. Finally, the **onChange** function of the **Tabs** component is registered to update the value of **currentIndex** in response to tab selection changes.

**How to develop**

1. Define the **currentIndex** property.
  ```
  @Component
  export default struct OutTabsComponent {
    @State currentIndex: number = 0;
    // ...
  }
  ```
2. Define the **tabBuilder()** method decorated with the @Builder decorator for custom style building.
  ```
  @Builder
  tabBuilder(index: number, name: string | Resource, icon: Resource) {
    Column() {
  
      SymbolGlyph(icon).fontColor([this.currentIndex === index
        ? $r('app.color.out_tab_bar_font_active_color')
        : $r('app.color.out_tab_bar_font_inactive_color')])
        .fontSize(25)
  
      Text(name)
        .margin({ top: 4 })
        .fontSize(10)
        .fontColor(this.currentIndex === index
          ? $r('app.color.out_tab_bar_font_active_color')
          : $r('app.color.out_tab_bar_font_inactive_color'))
    }
    .justifyContent(FlexAlign.Center)
    .height(Constants.FULL_HEIGHT)
    .width(Constants.FULL_WIDTH)
    .padding({ bottom: 60 })
  }
  ```
3. Pass the **tabBuilder()** method to **Tabs**, register the **onChange()** function with **Tabs**, and update the **currentIndex** property within the function.
  ```
  Tabs({
    // ...
  }) {
    TabContent() {
      InTabsComponent({ switchNext: this.switchNext })
    }.tabBar(this.tabBuilder(0, $r('app.string.out_bar_text_home'), $r('sys.symbol.house')))
    // ...
  }
  // ...
  .onChange((index: number) => {
    this.currentIndex = index;
  })
  ```

#### Sticky Tabs

On some secondary navigation pages, content such as banners or other high-priority elements is often placed above the secondary tabs. These elements exit the viewable area when scrolling upward. To provide a better user experience, it is recommended that the navigation bar stick to the top during upward scrolling, allowing users to easily switch between content.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/ixE7jKNuTASTOkhcXl3Q2g/en-us_image_0000002800268984.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4A76C33276D093D2E4FBA031E4C5BB48CBA9CDBA6F9CAECCC44DC8E9D95C4F5)

**How to implement**

You can set the [nestedScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#nestedscroll10) attribute of a scrollable component to control the scrolling order of the parent and child components, thereby achieving the effect of attaching the navigation bar to the top. Specifically, ensure that both **TabContent** and the upper-level parent component of **Tabs** are scrollable. Add the [nestedScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#nestedscroll10) attribute to the content component. Set the attribute to enable the parent component to move first when the user swipes up and the content component to move first when the user swipes down, thereby achieving the effect of attaching the navigation bar to the top.

**How to develop**

Nest the parent component of **Tabs** inside a **Scroll** component. The **List** component within **TabContent** displays the content. As the **List** component is inherently scrollable, you only need to configure its nested scrolling behavior.

```
Scroll() {
  Column() {
    BannerComponent()

    Stack({ alignContent: Alignment.TopEnd }) {
      // ...
      Column() {
        Tabs({
          // ...
        }) {
          ForEach(this.selectTabsViewModel.selectedTabs, (tab: TabItemViewModel, index: number) => {
            if (index === this.selectTabsViewModel.selectedTabs.length - 1) {
              TabContent() {
                List({ space: 10 }) {
                  // ...
                }
                // ...
                .nestedScroll({
                  scrollForward: NestedScrollMode.PARENT_FIRST,
                  scrollBackward: NestedScrollMode.SELF_FIRST
                })
              }
              // ...
            } else {
              // ...
            }
          }, (tab: TabItemViewModel, index: number) => index + '_' + JSON.stringify(tab))
        }
        // ...
      }
      .width(Constants.FULL_WIDTH)
      .height(Constants.FULL_HEIGHT)
      .backgroundColor($r('app.color.out_tab_bar_background_color'))
    }
  }
}
```

#### TabsBar Display Effects

In certain UI design styles, it may be necessary to apply specific visual effects to the tab bar, such as a frosted glass background effect for the home page navigation bar.

- You can set the [barOverlap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#baroverlap10) attribute of the **Tabs** component to blur the tab bar and overlay it on the tab content, and use the [barBackgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barbackgroundblurstyle11) attribute to implement the frosted glass effect.
  ```
  Tabs({
    // ...
  }) {
    // ...
  }
  // ...
  .barOverlap(true)
  .barBackgroundBlurStyle(BlurStyle.Thin)
  ```
  The bottom navigation bar overlaps the content area with a frosted glass effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/UUW6ak8ZR6mngWhlyGhWCg/en-us_image_0000002800109044.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEB7230896B8EF2FB2D178EEAD32D4CB4E36F873CFA46C9B849A4A7EFB984BD5)
- You can set the **clip** attribute of the **tabBar** using [barModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#tabsoptions15) to display the tab that exceeds the **tabBar** area. For details, see [Enabling Tabs to Exceed the Tab Bar Area](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#example-15-enabling-tabs-to-exceed-the-tab-bar-area).
  ```
  @Component
  export default struct OutTabComponent {
    // ...
    private controller: TabsController = new TabsController();
  
    aboutToAppear(): void {
      this.tabBarModifier.clip(false);
    }
  
    // ...
  
    build() {
      Column() {
        Tabs({
          // ...
          barModifier: this.tabBarModifier
        }) {
          // ...
        }
        // ...
  
      }
      .width('100%')
      .height('calc(100% + 60vp)')
      .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.BOTTOM])
    }
  }
  ```
  The icons in the bottom navigation bar can be beyond the navigation bar.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/Sq3PYKSeRqycQRrQP38PrA/en-us_image_0000002828548941.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B89B5EFDCD0BA318CD6564893B7ACFC66AD6BA8DF72EC7EEB2A66FF8C881F16A)
- You can configure [fadingEdge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#fadingedge10)(true) to implement the fade effect on the edges of the tab bar. For details, see [Setting Tab Bar Fading](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#example-5-setting-tab-bar-fading).
  ```
  Tabs({controller: this.subController}){
    // ...
  }
  .fadingEdge(this.isFadingEdge)
  ```
  The blur effect is applied to top navigation bar tabs when they approach the screen edges.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/YCyHVvTMQeGO--G89BFpfA/en-us_image_0000002828668865.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC51B71566C7D15964B8C128F55A4956F18F63305318E1CF2BFDF347099F997A)
- You can use the [setTabBarTranslate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#settabbartranslate13) and [setTabBarOpacity()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#settabbaropacity13) methods of **TabsController** to set the tab bar translation and opacity. For details, see [Setting Tab Bar Translation and Opacity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#example-12-setting-tab-bar-translation-and-opacity).
  ```
  @Component
  export default struct InTabComponent {
    // ...
    private subController: TabsController = new TabsController();
  
    onDidBuild(): void {
      if (this.isSetTabBarTranslateAndOpacity) {
        this.subController.setTabBarTranslate({x:-20,y:30});
        this.subController.setTabBarOpacity(0.5);
      }
    }
    // ...
  
    build() {
      Tabs({controller: this.subController}){
        // ...
      }
      // ...
      .barMode(BarMode.Scrollable)
    }
  }
  ```
  The top navigation bar is offset toward the bottom-left and exhibits a translucent effect.

When the content exceeds the length of the container, it is typically placed within a scrollable component. In such cases, the tab bar is hidden during upward scrolling and displayed during downward scrolling. In this case, the Tabs component is bound to the scrollable container component through the [bindTabsToScrollable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#bindtabstoscrollable13) or [bindTabsToNestedScrollable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#bindtabstonestedscrollable13) API. Because the scrolling behavior of **TabBar** is now bound to and controlled by the scrollable container, any offset or opacity values set manually via the **setTabBarOpacity** API will not take effect.

#### Tabs Swiping

The **Tabs** component offers rich user interaction features, with swipe-based interactions being particularly common. The following section introduces several features related to **Tabs** and swiping gestures.

#### Fixed Navigation Bar

When the content categories are relatively fixed and not scalable, a fixed navigation bar can be used. For example, it can be used for the bottom navigation bar, which generally contains 3 to 5 categories. The fixed navigation bar cannot be scrolled or dragged. The tab bar width is evenly distributed among the categories.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/HM5FQs25T4GaA73wQCZ9Yg/en-us_image_0000002800268986.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=3168D96321721BD17039B42BA2E9D4CB699AB44003C96144057948C46ACA85A9)

The [barMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barmode10) attribute of the **Tabs** component is used to determine whether the navigation bar can be scrolled. The default value is **BarMode.Fixed**.

```
Tabs({ barPosition: BarPosition.End }) {
  // TabContent: Home, Discover, Recommended, and Me
  // ···
}
.barMode(BarMode.Fixed)
```

#### Swiping Within Two-Layer Nested Tabs

In app development scenarios involving multi-layer nested **Tabs** components, when both parent and child **Tabs** components support the swipe-to-switch functionality, you must coordinate their swipe behaviors to avoid conflicts. A common approach is to prioritize swipe gestures for switching child **Tabs**. Only after the child **Tabs** have reached their last tab will swiping subsequently trigger tab switching in the parent **Tabs**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/Vwsdj8G0SaWmn4ryvG8qcw/en-us_image_0000002800109046.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B044FE792A4D6A33309806239B9932399C7469C4510BBB33EE492BFA3F07D0D)

**How to implement**

You can use [PanGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture) in combination with the changeIndex() method of [TabsController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#tabscontroller) to switch between double-layer tabs. Specifically, enable swipe-based switching for the child **Tabs** while disabling it for the parent **Tabs**; add a **PanGesture** event handler to the first or last page of the child **Tabs** to determine the swipe direction; based on the swipe direction, use the **changeIndex()** method of **TabsController** to switch to the corresponding tab of the parent **Tabs**. This ensures that swiping on intermediate tabs of the child **Tabs** only triggers tab switching within the child **Tabs**, while swiping on the last tab indirectly triggers tab switching in the parent **Tabs** via the **changeIndex()** method.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/lrosYHs0SD6dAgRnaqNEpA/en-us_image_0000002828548943.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B30692FD234EBC1433C52545CEBCBB22CD18175367E40AEA76D363BDF2AE7BCA)

**How to develop**

1. Define the [TabsController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#tabscontroller) attribute in the outer **Tabs** component, and the state attribute variable **switchNext** and its listener function that are bidirectionally bound to the inner **Tabs** component. When a tab switch is required, use **TabsController** to switch to the corresponding tab. Since the outer and inner **Tabs** in this example are encapsulated into separate custom components, a @Link-decorated variable **switchNext** is required to serve as the interaction medium between the parent and child components.
  ```
  @Component
  export default struct OutTabsComponent {
    // ...
    @State @Watch('onchangeSwitchNext') switchNext: boolean = false;
    // ...
    onchangeSwitchNext() {
      if (this.switchNext) {
        this.switchNext = false;
        this.tabsController.changeIndex(1);
      }
    }
    // ...
    build() {
      Tabs({
        // ...
        controller: this.tabsController,
      }) {
        TabContent() {
          InTabsComponent({ switchNext: this.switchNext })
        }.tabBar(this.tabBuilder(0, $r('app.string.out_bar_text_home'), $r('sys.symbol.house')))
        // ...
      }
      // ...
    }
  }
  ```
2. The inner **Tabs** component registers a swipe event handler within the last **TabContent** to listen for left-swiping gestures. When triggered, it modifies the value of the **switchNext** variable, which is passed to the outer **Tabs** component to initiate a tab switch.
  ```
  @Component
  export default struct InTabsComponent {
    // ...
    @Link switchNext: boolean;
    // ...
    build() {
      // ...
              Tabs({
                // ...
              }) {
                ForEach(this.selectTabsViewModel.selectedTabs, (tab: TabItemViewModel, index: number) => {
                  if (index === this.selectTabsViewModel.selectedTabs.length - 1) {
                    TabContent() {
                      // ...
                    }
                    .tabBar(this.tabBuilder(index, tab))
                    .gesture(PanGesture(new PanGestureOptions({ direction: PanDirection.Left })).onActionStart(() => {
                      this.switchNext = true;
                    }))
                    // ...
                  } else {
                    // ...
                  }
                }, (tab: TabItemViewModel, index: number) => index + '_' + JSON.stringify(tab))
              }
              // ...
    }
  }
  ```
3. Note that swipe-based switching may fail in scenarios using custom transition animations. Therefore, you need to comment out the registration of the transition animation function.
  ```
  Tabs({
    barPosition: BarPosition.Start,
    controller: this.subsController,
    barModifier: this.tabBarModifier
  }) {
    // ...
  }
  .customContentTransition(this.customContentTransition)
  ```

#### Scrollable Tab Bar + More Button

A scrollable tab bar is typically used in top or sidebar navigation. When there are numerous content categories that cannot all be displayed within the screen area, this tab bar allows users to scroll to access hidden tabs.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/a-2s5YSDRPuvyIVYIM4tYg/en-us_image_0000002828668867.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECB96F7F77D2B2101B1F7262CE9DA60A96921040D8FCC9F5254891F947A97203)

**How to implement**

You can set the [barMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barmode) attribute of the Tabs component to BarMode.Scrollable to implement a scrollable tab bar. To add more buttons, you can use the Stack layout and the [barModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#tabsoptions15) function. Specifically, overlay a **More** button at the end of the **TabBar** area of the **Tabs** component using a stack layout. When tapped, this button can trigger a popup dialog where custom tabs can be displayed.

**How to develop**

Set the barMode attribute to BarMode.Scrollable and use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-stack-layout) layout to add more buttons to the upper right corner of the **TabBar**.

```
Stack({ alignContent: Alignment.TopEnd }) {
  Row() {
    Image($r('app.media.more'))
      // ...
      .onClick(() => {
        this.showSelectTabsComponent = !this.showSelectTabsComponent;
      })
  }
  // ...
  .zIndex(1)
  .bindSheet($$this.showSelectTabsComponent, this.sheetBuilder(), {
    detents: [SheetSize.MEDIUM, SheetSize.MEDIUM, 500],
    preferType: SheetType.BOTTOM,
    title: { title: $r('app.string.bind_sheet_title') },
    onWillDismiss: (dismissSheetAction: DismissSheetAction) => {
      this.selectTabsViewModel.updateSelectedTabs();
      if (this.selectTabsViewModel.selectedTabs.length > 0) {
        this.subsController.changeIndex(0);
      }
      dismissSheetAction.dismiss();
    }
  })
  Column() {
    Tabs({
      // ...
    }) {
      // ...
    }
    // ...
    .barMode(BarMode.Scrollable)
    // ...
  }
  .width(Constants.FULL_WIDTH)
  .height(Constants.FULL_HEIGHT)
  .backgroundColor($r('app.color.out_tab_bar_background_color'))
}
```

#### Disabling Swipe-to-Switch for TabContent

By default, the navigation bar supports the swipe-to-switch functionality. However, in cases involving multi-level nested navigation or when other components within the navigation bar require swipe gestures, you can disable the swipe-to-switch feature of the **Tabs** component to avoid response conflicts. You can disable the function of switching tabs by swiping **TabContent** by setting the [scrollable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#scrollable) attribute of the **Tabs** component to **false**. Similarly, to disable the edge bounce effect, set [edgeEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#edgeeffect12) to EdgeEffect.None.

Sample code:

```
build() {
  Tabs({
    // ...
  }) {
    // ...
  }
  // ...
  .scrollable(true)
  // ...
}
```

#### Tabs Loading and Updating

During development with the **Tabs** component, especially when using it as secondary navigation, service requirements often demand finer control over the behavior of the tabs. The following section introduces several scenarios for customizing the tab display logic.

#### Displaying Specified Tabs and Preloading

By default, **TabContent** of a **Tabs** component loads when the tab is selected for the first time. If the content within **TabContent** is complex or involves heavy initialization logic, the loading speed may be slow, which can affect the smoothness of tab switching and degrade the user experience. In such cases, preloading the corresponding tab before switching can significantly improve operational fluency.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/Wt2FP1hBSfyV81CgPCNwOg/en-us_image_0000002800268988.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5BD75051970614661A0F64264B7667A2DDBC6A9DE8D45E1F7AA3CD563471FFD)

**How to implement**

You can use the [preloadItem()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#preloaditems12) method of [TabController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#tabscontroller) to preload a specified child node. This method accepts an array of indices to be preloaded. If called without parameters, it preloads all specified child nodes at once. For performance reasons, load child nodes in batches. In the sample code, when a certain tab is switched to, the content of the tabs immediately to the left and right of the selected tab are preloaded.

**How to develop**

Define the subsController attribute and invoke [preloadItem()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#preloaditems12) in the onChange function of the Tabs component to preload the tabs on both sides of the current tab.

```
@Component
export default struct InTabsComponent {
  // ...
  private subsController: TabsController = new TabsController();
  // ...
  build() {
    // ...
            Tabs({
              // ...
              controller: this.subsController,
              // ...
            }) {
              // ...
            }
            // ...
            .onChange((index: number) => {
              this.focusIndex = index;
              this.tabBarItemScroller.scrollToIndex(index, true, ScrollAlign.CENTER);
              let preloadItems: number[] = [];
              if (index - 1 >= 0) {
                preloadItems.push(index - 1);
              }
              if (index + 1 < this.selectTabsViewModel.selectedTabs.length) {
                preloadItems.push(index + 1);
              }
              this.subsController.preloadItems(preloadItems);
            })
            // ...
  }
}
```

#### Switching to a Specified Tab

Non-custom navigation bars follow the default switching logic. If you are using a custom navigation bar, you must manually implement the logic for switching tabs so that when the user switches to a tab, the application displays the corresponding tab page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/oqz8K7RHQOSO9uuJRcAR6w/en-us_image_0000002800109048.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=724EFC8F2C00A1E49CC81B32EFA809A68AFA5E7E0D2A303F137D5F1A5B358E98)

From API version 18, the [onSelected](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#onselected18) event method provided by Tabs can be used to listen to the index change and pass the index value of the selected element to selectIndex to implement tab switching.

```
// To use it as the entry of a page, uncomment @Entry and delete the export keyword.
// @Entry
@Component
export struct ContentPageNoAndTabLinkage {

  @State selectIndex: number = 0;
  @Builder tabBuilder(title: Resource, targetIndex: number) {
    Column() {
      Text(title)
        .fontColor(this.selectIndex === targetIndex ? '#1698CE' : '#6B6B6B')
    }
  }
  build() {
    NavDestination() {
      Column({ space: 12 }) {
        // ...
          Tabs({ barPosition: BarPosition.End }) {
            TabContent() {
              // The value in the app.string.homepage_content resource file is "Home tab content."
              Text($r('app.string.homepage_content')).width('100%').height('100%').backgroundColor('rgb(213,213,213)')
                .fontSize(40).fontColor(Color.Black).textAlign(TextAlign.Center)
            // The value in the app.string.homepage resource file is "Home."
            }.tabBar(this.tabBuilder($r('app.string.homepage'), 0))

            TabContent() {
              // The value in the app.string.discover_content resource file is "Discover tab content."
              Text($r('app.string.discover_content')).width('100%').height('100%').backgroundColor('rgb(112,112,112)')
                .fontSize(40).fontColor(Color.Black).textAlign(TextAlign.Center)
            // The value in the app.string.discover resource file is "Discover."
            }.tabBar(this.tabBuilder($r('app.string.discover'), 1))

            TabContent() {
              // The value in the app.string.recommend_content resource file is "Recommended tab content."
              Text($r('app.string.recommend_content')).width('100%').height('100%').backgroundColor('rgb(39,135,217)')
                .fontSize(40).fontColor(Color.Black).textAlign(TextAlign.Center)
            // The value in the app.string.recommend resource file is "Recommended."
            }.tabBar(this.tabBuilder($r('app.string.recommend'), 2))

            TabContent() {
              // The value in the app.string.mine_content resource file is "Me tab content."
              Text($r('app.string.mine_content')).width('100%').height('100%').backgroundColor('rgb(0,74,175)')
                .fontSize(40).fontColor(Color.Black).textAlign(TextAlign.Center)
            }
            // The value in the app.string.mine resource file is "Me."
            .tabBar(this.tabBuilder($r('app.string.mine'), 3))
          }
          .animationDuration(0)
          .backgroundColor('#F1F3F5')
          .onSelected((index: number) => {
            this.selectIndex = index;
          })
        // ...
      }
      .width('100%')
      // ...
    }
    // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/tv0JEgB3TN-4-1vbZBGwHA/en-us_image_0000002828548945.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E74197C47ED7463A7154A0A73ADEBF724DA3F4213FC90CFFA205C4E60E957A4)

To enable switching between content pages and tabs without swiping, you can pass **currentIndex** to the **index** parameter of **Tabs**. By changing the value of **currentIndex**, you can navigate to the content page corresponding to a specific index. Alternatively, use [TabsController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#tabscontroller), which is the controller for the **Tabs** component, to manage switching of tabs. By using the **changeIndex** API of **TabsController**, you can set your application to display the tab content corresponding to the specified index.

```
// ...
  @State currentIndex: number = 2;
  @State currentAnimationMode: AnimationMode = AnimationMode.CONTENT_FIRST;
  private controller: TabsController = new TabsController();

  // ...
              Tabs({ barPosition: BarPosition.End, index: this.currentIndex, controller: this.controller }) {
                // ...
              }
              .animationDuration(0)
              .height(300)
              .animationMode(this.currentAnimationMode)
              .onChange((index: number) => {
                this.currentIndex = index;
              })

              // The value in the app.string.ContentWillChange_animationMode resource file is "Dynamically Change AnimationMode."
              Button($r('app.string.ContentWillChange_animationMode')).width('50%').margin({ top: 20 })
                .onClick(()=>{
                  if (this.currentAnimationMode === AnimationMode.CONTENT_FIRST) {
                    this.currentAnimationMode = AnimationMode.ACTION_FIRST;
                  } else if (this.currentAnimationMode === AnimationMode.ACTION_FIRST) {
                    this.currentAnimationMode = AnimationMode.NO_ANIMATION;
                  } else if (this.currentAnimationMode === AnimationMode.NO_ANIMATION) {
                    this.currentAnimationMode = AnimationMode.CONTENT_FIRST_WITH_JUMP;
                  } else if (this.currentAnimationMode === AnimationMode.CONTENT_FIRST_WITH_JUMP) {
                    this.currentAnimationMode = AnimationMode.ACTION_FIRST_WITH_JUMP;
                  } else if (this.currentAnimationMode === AnimationMode.ACTION_FIRST_WITH_JUMP) {
                    this.currentAnimationMode = AnimationMode.CONTENT_FIRST;
                  }
                })

              // The value in the app.string.ContentWillChange_changeIndex resource file is "Dynamically Change Index."
              Button($r('app.string.ContentWillChange_changeIndex')).width('50%').margin({ top: 20 })
                .onClick(() => {
                  this.currentIndex = (this.currentIndex + 1) % 4;
                })

              Button('changeIndex').width('50%').margin({ top: 20 })
                .onClick(() => {
                  let index = (this.currentIndex + 1) % 4;
                  this.controller.changeIndex(index);
                })
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/3UgmUcNrRRey3sTEYQfm7g/en-us_image_0000002828668869.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=E55874EB2E998685E34C3E5C8B8BCC7EB9754054EA554AFB6B34ABBAD41DAB1C)

You can use the [onContentWillChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#oncontentwillchange12) API of the **Tabs** component to customize the interception callback. The interception callback function is called when a new page is about to be displayed. If the callback returns **true**, the tab can switch to the new page. If the callback returns **false**, the tab cannot switch to the new page and will remain on the current page.

```
Tabs({ barPosition: BarPosition.End, index: this.currentIndex, controller: this.controllerTwo }) {
  // ...
}
// ...
.onContentWillChange((currentIndex, comingIndex) => {
  if (comingIndex === 2) {
    return false;
  }
  return true;
})
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/ConGwXtNTnqMmQmU0EzYlg/en-us_image_0000002800268990.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=67443AC1932615D255ADFAA427D88C2FD11E4B87A7BD143A9B0BAEF5D71AF4EE)

#### Adding and Deleting Tabs

In daily app development, there is often a need to implement functionality allowing users to customize their channel selection. Typically, these customized channels are displayed through the **Tabs** component, requiring dynamic updates to the tabs. This example uses a pair of parent and child components to demonstrate this functionality. The parent component is responsible for displaying the tabs and their content, with a **More** button positioned at the far right of the tab bar. Tapping this button triggers a popup window for users to select the tabs they wish to display. The content of this popup is provided by the child component. After the popup is closed, the tabs in the parent component are updated accordingly.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/U9YFXo30T5OsWjMpRUhXag/en-us_image_0000002800109050.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=66010683E77DF42D8640FDD50149CAE3EE33EB8EAC7E688E8AC52161D844E27D)

**How to implement**

A **selectTabsViewModel** object is defined, containing an array **allTabs** representing all selectable tabs and an array **selectedTabs** representing the selected tabs to be displayed. This object is bound to both the parent component **InTabComponent** and the child component **SelectTabsComponent** via [@Link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-link). The child component **SelectTabsComponent** serves as a popup for tab selection. After selection is completed, the popup is closed, and the **selectedTabs** array in the **selectTabsViewModel** object is updated, triggering a refresh of the tabs in the parent component **InTabComponent**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/x-0DvRo8SJ24zVNsFxI4dg/en-us_image_0000002828548947.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=DBD1775B87E7C45CCBB1182CA9BCE02EF7F275CBF2D21806721FE3C85A88D5BC)

**How to develop**

1. Define the SelectTabsViewModel class, which contains the **allTabs** property (array of all available tabs), the **selectedTabs** property (array of tabs to be displayed), and the **updateSelectedTabs()** method (for updating the array of tabs to be displayed).
  ```
  @Observed
  class TabItemArray extends Array<TabItemViewModel> {
  }
  
  @Observed
  export default class SelectTabsViewModel {
    allTabs: TabItemArray = new TabItemArray();
    selectedTabs: TabItemArray = new TabItemArray();
    // ...
  
    async loadTabs(ctx: Context) {
      // ...
    }
  
    updateSelectedTabs() {
      let tempTabs: TabItemViewModel[] = [];
      for (let tab of this.allTabs) {
        if (tab.isChecked) {
          tempTabs.push(tab);
        }
      }
      this.selectedTabs = tempTabs;
    }
  }
  ```
2. Define the **selectTabsViewModel** property in **InTabsComponent** and initialize it in the **aboutToAppear()** method.
  ```
  @Component
  export default struct InTabsComponent {
    @State selectTabsViewModel: SelectTabsViewModel = new SelectTabsViewModel();
    // ...
    async aboutToAppear() {
      // ...
  
      await this.selectTabsViewModel.loadTabs(this.ctx);
      // ...
    }
    // ...
  }
  ```
3. Bind the **selectTabsViewModel.selectedTabs** property to the tabs of **Tabs** using the **ForEach** component.
  ```
  Tabs({
    // ...
  }) {
    ForEach(this.selectTabsViewModel.selectedTabs, (tab: TabItemViewModel, index: number) => {
      if (index === this.selectTabsViewModel.selectedTabs.length - 1) {
        TabContent() {
          // ...
        }
        .tabBar(this.tabBuilder(index, tab))
        // ...
      } else {
        // ...
      }
    }, (tab: TabItemViewModel, index: number) => index + '_' + JSON.stringify(tab))
  }
  ```
4. Initialize **SelectTabsComponent** in the popup window triggered by the **More** button, and pass the **selectTabsViewModel** property as a two-way bound property. In the popup close event handler, call the **selectTabsViewModel.updateSelectedTabs()** method to update the components that need to be displayed.
  ```
  @Builder
  sheetBuilder() {
    SelectTabsComponent({ selectTabsViewModel: this.selectTabsViewModel })
  }
  build() {
    Scroll() {
      Column() {
        BannerComponent()
  
        Stack({ alignContent: Alignment.TopEnd }) {
          Row() {
            Image($r('app.media.more'))
              // ...
              .onClick(() => {
                this.showSelectTabsComponent = !this.showSelectTabsComponent;
              })
          }
          // ...
          .zIndex(1)
          .bindSheet($$this.showSelectTabsComponent, this.sheetBuilder(), {
            detents: [SheetSize.MEDIUM, SheetSize.MEDIUM, 500],
            preferType: SheetType.BOTTOM,
            title: { title: $r('app.string.bind_sheet_title') },
            onWillDismiss: (dismissSheetAction: DismissSheetAction) => {
              this.selectTabsViewModel.updateSelectedTabs();
              if (this.selectTabsViewModel.selectedTabs.length > 0) {
                this.subsController.changeIndex(0);
              }
              dismissSheetAction.dismiss();
            }
          })
          // ...
        }
      }
    }
    // ...
  }
  ```
5. In **SelectTabsComponent**, dynamically generate a series of toggle components based on the data from the **selectTabsViewModel.allTabs array**. For each toggle component, register an **onChange()** event handler. Within this handler, modify the **isChecked** property of the corresponding tab to reflect its selection state. This updated state is then consumed by the **selectTabsViewModel.updateSelectedTabs()** method to refresh the collection of displayed tabs.
  ```
  @Component
  export default struct SelectTabsComponent {
    @State checkedChange: boolean = false;
    @Link selectTabsViewModel: SelectTabsViewModel;
  
    build() {
      Grid() {
        ForEach(this.selectTabsViewModel.allTabs, (tab: TabItemViewModel) => {
          GridItem() {
            Row() {
              Toggle({ type: ToggleType.Button, isOn: tab.isChecked }) {
                // ...
              }
              // ...
              .onChange((isOn: boolean) => {
                tab.isChecked = isOn;
                this.checkedChange = !this.checkedChange;
              })
            }
          }
        }, (tab: TabItemViewModel, index: number) => index + '_' + JSON.stringify(tab))
      }
      .columnsTemplate(('1fr 1fr 1fr 1fr') as string)
      .height(Constants.FULL_HEIGHT)
    }
  }
  ```

#### Controlling the Number of Cached Pages

Since API version 19, you can use the [cachedMaxCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#cachedmaxcount19) API to set the maximum number of cached child components and specify the cache mode. By default, all **TabContent** components are preloaded when the **Tabs** component is created, and the loaded pages remain in memory, which may cause performance and memory issues. In this case, you can set the [cachedMaxCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#cachedmaxcount19) attribute to control the number of cached pages. After this attribute is set, pages are not preloaded and the lazy loading mechanism is used (pages are loaded only when they are switched to). When a page is switched to, the system determines whether to retain or release the page based on the value of [TabsCacheMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#tabscachemode19).

- When **TabsCacheMode** is set to **CACHE_BOTH_SIDE**, the currently displayed child component and the adjacent components on both sides are cached.
- When **TabsCacheMode** is set to **CACHE_LATEST_SWITCHED**, the currently displayed child component and the most recently switched child component are cached.
- If a page switching animation is enabled and users switch directly from page 1 to page 3, the animation will include page 2, causing it to be temporarily loaded. If page 2 falls outside the cache range, it will be released immediately after the page switching animation completes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/TeScydzaTLePlQsdIvfevQ/en-us_image_0000002828668871.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=881DCF91214E849358B1155E95B70684262E3A1BE6C79EEF0DECFEDCBC2AA0EB)

```
// To use it as the entry of a page, uncomment @Entry and delete the export keyword.
// @Entry
@Component
export struct NumberOfCachesTabBar {
  build() {
    // ...
          Tabs({ barPosition: BarPosition.Start }) {
            TabContent() {
              MyComponent({ color: '#00CB87' })
            }.tabBar(SubTabBarStyle.of('green'))

            TabContent() {
              MyComponent({ color: '#007DFF' })
            }.tabBar(SubTabBarStyle.of('blue'))

            TabContent() {
              MyComponent({ color: '#FFBF00' })
            }.tabBar(SubTabBarStyle.of('yellow'))

            TabContent() {
              MyComponent({ color: '#E67C92' })
            }.tabBar(SubTabBarStyle.of('pink'))

            TabContent() {
              MyComponent({ color: '#FF0000' })
            }.tabBar(SubTabBarStyle.of('red'))
          }
          .width(360)
          .height(296)
          .backgroundColor('#F1F3F5')
          .cachedMaxCount(2, TabsCacheMode.CACHE_BOTH_SIDE)
          // ...
  }
}

@Component
struct MyComponent {
  private color: string = '';

  aboutToAppear(): void {
    console.info('aboutToAppear backgroundColor:' + this.color);
  }

  aboutToDisappear(): void {
    console.info('aboutToDisappear backgroundColor:' + this.color);
  }

  build() {
    Column()
      .width('100%')
      .height('100%')
      .backgroundColor(this.color)
  }
}
```

Based on the preceding example code, the caching behavior in different scenarios is as follows:

1. As shown in the figure, the default page flip animation is used, the **CACHE_BOTH_SIDE** mode is used, and n is set to **2**. When you click the **TabBar** to switch to the yellow page, **TabContent1** to **TabContent3** are cached. When you switch to the red page, **TabContent1** and **TabContent2** are released, and **TabContent3** to **TabContent5** are cached.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/pH8vqZSbSYOD3SJcW63yRA/en-us_image_0000002800268992.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DD45175C3D229BCA0C376CB7D7D810C0D7CF74E445C5D5980D4A76CAA89A739)
2. As shown in the figure, the default page switching animation is enabled and the **CACHE_LATEST_SWITCHED** mode is used with **n=2**. When users switch to the yellow page using the tab bar, **TabContent1** and **TabContent3** are cached while **TabContent2** is released. Subsequently switching to the red page caches **TabContent1**, **TabContent3**, and **TabContent5**, while releasing **TabContent4**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/MYHj-1mqTgWYahtk-MPXvA/en-us_image_0000002800109052.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=228DBAF06BAC8B85997D29BDDA1E0FF650C2AE8B86D2BC8BD0363F45737B46E6)
3. As shown in the figure, the default page switching animation is disabled and the **CACHE_BOTH_SIDE** mode is used with **n=2**. When users switch to the yellow page using the tab bar, TabContent1 and TabContent3 are cached. Subsequently switching to the red page caches **TabContent3** and **TabContent5**, while releasing **TabContent1**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/0g-P-VqVQxGs65UQFmj61g/en-us_image_0000002828548949.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B60C99A8A6B686FCEB54804ECAAD4E0C02DC1788A3A159F5E431702C7EE9993)
4. As shown in the figure, the page flip animation is disabled, the CACHE_LATEST_SWITCHED mode is used, and n is set to 2. When you click the TabBar to switch to the yellow page, TabContent1 and TabContent3 are cached. Subsequently switching to the red page caches TabContent1, TabContent3, and TabContent5.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/RlfcS7ofRYmnALxXNsEnsw/en-us_image_0000002828668873.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEF550ADC7150BF72D1C5BDEE6D2EB3488EB3DE7DAFF7CA35CD6D1F2F3D7DD20)

#### Tabs Transition Animation

#### TabContent Transition Animation

The default tab switching animation for **Tabs** is a translation animation. If you need to implement more advanced animations, implement custom animations using the APIs provided by **Tabs**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/kLOEmf__QxypqvXgDbWoHA/en-us_image_0000002800268994.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=45D2D8A1D3BB554C9AD25E4996E8920DE6E403B3D2010BE92F19D923808A7828)

**How to implement**

Use the [customContentTransition()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#customcontenttransition11) function to customize the animation for switching between tab pages. This scenario employs property animation—you can define animatable properties decorated with @State and bind these properties to the corresponding tabs in the **build()** method. Here, the fade-in and fade-out animation uses the **scale** and **opacity** properties of **TabContent** as the animatable properties. Then, in the [customContentTransition()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#customcontenttransition11) function, set the values of the properties that can be animated in the start frame and end frame of the animation. The system will automatically complete the intermediate frames to generate the animation. For details about property animation, see [Implementing Property Animation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-attribute-animation-apis).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/GlFleOF0TjCNSygKvVbqzg/en-us_image_0000002800109054.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=779D6D243DA7653B0C3C7F35362C3B2E9F392FBCA092D840D87358EFCB708E46)

- When a custom transition animation is used, the default transition animation of the Tabs component will be disabled, and tabs cannot be switched via swipe gestures.
- Setting customContentTransition to undefined disables the custom transition animation and reverts to the component's default transition animation.
- Custom transition animations currently do not support interruption mid-playback.
- At present, custom transition animations are only supported in the following two triggering scenarios: tapping on a tab and calling the TabsController.changeIndex() method.

**How to develop**

1. Define the array of properties required for the animation.
  ```
  @Component
  export default struct InTabsComponent {
    // ...
    @State scaleList: number[] = [];
    @State opacityList: number[] = [];
    // ...
  }
  ```
2. Bind the property array to the corresponding tab.
  ```
  Tabs({
    // ...
  }) {
    ForEach(this.selectTabsViewModel.selectedTabs, (tab: TabItemViewModel, index: number) => {
      if (index === this.selectTabsViewModel.selectedTabs.length - 1) {
        TabContent() {
          // ...
        }
        // ...
        .opacity(this.opacityList[index])
        .scale({
          x: this.scaleList[index], y: this.scaleList[index]
        })
      } else {
        // ...
      }
    }, (tab: TabItemViewModel, index: number) => index + '_' + JSON.stringify(tab))
  }
  ```
3. Define the custom transition function for **Tabs**.
  ```
  @Component
  export default struct InTabsComponent {
    // ...
    @State scaleList: number[] = [];
    @State opacityList: number[] = [];
    // ...
    private animateDuration: number = 1000;
    private animateTimeout: number = 1000;
    private customContentTransition: (from: number, to: number) => TabContentAnimatedTransition =
      (from: number, to: number) => {
        let tabContentAnimatedTransition = {
          timeout: this.animateTimeout,
          transition: (proxy: TabContentTransitionProxy) => {
            this.scaleList[from] = 1.0;
            this.scaleList[to] = 0.5;
            this.opacityList[from] = 1.0;
            this.opacityList[to] = 0.5;
            this.getUIContext().animateTo({
              duration: this.animateDuration,
              onFinish: () => {
                proxy.finishTransition();
              }
            }, () => {
              this.scaleList[from] = 0.5;
              this.scaleList[to] = 1.0;
              this.opacityList[from] = 0.5;
              this.opacityList[to] = 1.0;
            });
          }
        } as TabContentAnimatedTransition;
        return tabContentAnimatedTransition;
      };
  
    // ...
  }
  ```
4. Pass the transition function as a parameter to the **customContentTransition()** method of **Tabs**.
  ```
  Tabs({
    barPosition: BarPosition.Start,
    controller: this.subsController,
    barModifier: this.tabBarModifier
  }) {
    // ...
  }
  .customContentTransition(this.customContentTransition)
  ```

#### Custom Tab Switching Synchronization

In custom tab styles, where the visual appearance differs between selected and unselected states, the tab styling depends on the switching actions of the **Tabs** component. This requires synchronized behavior between the tabs: during tab switching, the tab style should update automatically.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/ljOkQDD9TwqOcq3TQ4LwiA/en-us_image_0000002828548951.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7B6BE558377C74DD55FEFC055CB58A3D6AF7CB7DD9512B11060AC7DE7E2F957)

**How to implement**

The synchronization effect between the **TabBar** and **TabContent** during tab switching can be customized using the **onChange** event. The specific approach involves defining a @State-decorated variable,** currentIndex**, to identify the index of the currently displayed tab. Then, register a handler function via the **onChange()** method to update **currentIndex**, ensuring it remains consistent with the index of the selected tab. In the tab style implementation, the displayed style is determined by comparing **currentIndex** with each tab's index. Changes to the **currentIndex** property will automatically trigger updates to the tab styles.

**How to develop**

Define the **currentIndex** property and the **tabBuilder** method, and update the value of **currentIndex** within the **onChange** function.

```
@Component
export default struct OutTabsComponent {
  @State currentIndex: number = 0;
  // ...
  @Builder
  tabBuilder(index: number, name: string | Resource, icon: Resource) {
    Column() {

      SymbolGlyph(icon).fontColor([this.currentIndex === index
        ? $r('app.color.out_tab_bar_font_active_color')
        : $r('app.color.out_tab_bar_font_inactive_color')])
        .fontSize(25)

      Text(name)
        .margin({ top: 4 })
        .fontSize(10)
        .fontColor(this.currentIndex === index
          ? $r('app.color.out_tab_bar_font_active_color')
          : $r('app.color.out_tab_bar_font_inactive_color'))
    }
    // ...
  }
  build() {
    Tabs({
      // ...
    }) {
      // ...
    }
    // ...
    .onChange((index: number) => {
      this.currentIndex = index;
    })
    // ...
  }
}
```

#### Supporting Aging-Friendly Design

In aging-friendly scenarios with large font sizes, the bottom tab bar offers a dialog box with large fonts for content display. When the component detects a large font setting, it constructs a long-press dialog box based on the configured text and icons. After the user long-presses the tab bar and then swipes in the dialog box to switch to the next tab, the dialog box updates with content of the new tab. Upon releasing, the dialog box closes and the UI switches to the corresponding tab page.

The dialog is applicable only to the bottom tab page [BottomTabBarStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#bottomtabbarstyle9).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/SMcFXgE_S96vFs9teQnp5A/en-us_image_0000002828668875.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3EA0EBA73E3591125676564397B6418348C0E3407C3F8995357A98B09436E95)

```
// To use it as the entry of a page, uncomment @Entry and delete the export keyword.
// @Entry
@Component
export struct AgeFriendlyTabs {
 
  build() {
    NavDestination() {
      Column() {
        Tabs({ barPosition: BarPosition.End }) {
          TabContent() {
            Column().width('100%').height('100%').backgroundColor(Color.Pink)
          }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_app_icon'), 'OverLength'))
 
          TabContent() {
            Column().width('100%').height('100%').backgroundColor(Color.Yellow)
          }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_app_icon'), 'SixLine'))
 
          TabContent() {
            Column().width('100%').height('100%').backgroundColor(Color.Blue)
          }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_app_icon'), 'Blue'))
 
          TabContent() {
            Column().width('100%').height('100%').backgroundColor(Color.Green)
          }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_app_icon'), 'Green'))
        }
        .vertical(false)
        .scrollable(true)
        .barMode(BarMode.Fixed)
        .width('100%')
        .backgroundColor(0xF1F3F5)
      }.width('80%').height(200)
      .margin({ top: 200 })
    }
  }
}
```

#### FAQs

#### How Do I Implement Lazy Loading of Pages?

The **Tabs** component does not support lazy loading natively. To implement the lazy loading effect on a page, you can customize the **TabBar** and [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-looping) components and use the [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach) to implement lazy loading and release of the page. When using the **Tabs** component, retain only the **TabBar** and leave the **TabContent** section empty. Replace the **TabContent** with a **Swiper** component to display the actual content. Define a numeric attribute **currentIndex**, and use the [TabsController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#tabscontroller), [SwiperController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#swipercontroller), and **onchange** functions to bind the **Tabs** and **Swiper** components to each other. This approach is effective because the **Swiper** component supports the **LazyForEach** component, whereas the native **Tabs** component does not. By using **LazyForEach** within the **Swiper** to render content, lazy loading effects equivalent to **Tabs** can be achieved.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/TphKdc4tTA-8v3tw53p59Q/en-us_image_0000002800268996.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=A93EDE3FCA4C874372F08CD3220ACDC0BF20BB24305D019A8F12486D595FEDD6)

For details, see [Implementing Lazy Loading and Resource Release of Pages](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#example-13-implementing-lazy-loading-and-resource-release-of-pages).

#### Sample Code

- Implementing Common Navigation Styles Using the Tabs Component
- Adding and Deleting Tabs Using the Tab Component
