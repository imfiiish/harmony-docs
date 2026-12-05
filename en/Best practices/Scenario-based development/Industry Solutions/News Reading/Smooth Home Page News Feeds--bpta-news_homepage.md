---
title: "Smooth Home Page News Feeds"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-news_homepage
fileName: bpta-news_homepage
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > News Reading"
updated: "2026-11-23 13:52:14"
---
# Smooth Home Page News Feeds

#### Overview

This solution guides news page developers in building a news home page from scratch. It covers the implementation of common features and smooth experience, including address selection, dynamic icons and smooth animations for [tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) and content switching, pull-down-to-refresh, pull-up-to-load, and feed streams on the home page.

#### Introduction to the Scenario

This section describes the main operations within a news app, including tab and content switching on the home page, refreshing the page by pulling down and loading more content by scrolling up, and navigating from the home page to the address selection page to change the location.

- Final effect
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/ze674gzpQMCBhNr9Q9AlxA/en-us_image_0000002824005191.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEAD0D0314086830E3C775003D34162EA1CFAF2C7ECA5D0C4E6D09F1664D2E67)

- Procedure
  1. Request the user's consent to access their geographical locations.
  2. Tap the location information to go to the address selection page and change the current location.
  3. Tap a tab at the top or swipe left or right to switch pages and tabs.
  4. Tap a tab at the bottom to switch between tabs.
  5. Pull down to refresh the page.
  6. Pull up to load page information.
  7. Tap the button in the lower right corner to return to the top.

#### Solution Overview

#### Usage Scope

This solution applies to the home page of news apps, where native components and third-party components are used to implement the home page and its functionalities.

#### Advantages

This solution improves the home page experience in smoothness and accessibility. The advantages are as follows:

1. Smooth navigation bar switching with a response delay of 51 ms.
2. Smooth horizontal swiping with a response delay of 67 ms.
3. Precise location positioning on the address selection page for easy quick city selection.
4. Smooth bottom tab switching with a delay of 349 ms.
5. Support for pull-down-to-refresh and pull-up-to-load on pages, with smooth bounce animations and no frame drops. The pull-down-to-refresh response delay is 153 ms, and the pull-up-to-load response delay is 150 ms.

#### Scenario Analysis

#### Typical Scenarios and Implementation

- Solution
  | Scenario | Description | Implementation |
  | --- | --- | --- |
  | Smooth navigation bar switching | Tap a tab or swipe left or right to switch pages and tabs. | Add an event that can be triggered when the animation of the **Tabs** component starts. |
  | Smooth bottom tab switching | An animation is displayed during bottom tab switching. | Add a [lottie](https://gitcode.com/CPF-ApplicationTPC/lottieArkTS/blob/master/README.md) animation. |
  | Pull-up-to-load and pull-down-to-refresh | Pull up to load more news or pull down to refresh the page, both featuring engaging loading effects. | Third-party library [PullToRefresh](https://gitcode.com/CPF-ApplicationTPC/ohos_pull_to_refresh/blob/master/README.md) component |
  | Home page feed stream | The home page displays a smooth-flowing list of images and text. | Use [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-lazyforeach) to render child components for lazy loading. |
  | Address selection page | The page supports address selection, locating, initial letter search, and fuzzy search. | Use the location service and [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer) component. |

#### Implementation

#### Smooth Navigation Bar Switching

Add an animation start event for the **Tabs** component. This ensures synchronization between page content switching and tab style switching. Below shows an example.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/Ki553tznSTur52OelHW_1w/en-us_image_0000002823965201.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=A070EC7739C8268DF080757D87F367C75C23E53EE102CB65A12315AA23EA6F05)

- Animation start event
  You are advised to use the **onAnimationStart()** event to set the tab switching animation, as **onChange()** triggers the animation after the page switch and **onClick** may cause a conflict with page switching.
  ```
  // TabBar.ets
  @Builder
  TabBuilder(id: number, index: number) {
    Column() {
      Text(this.tabBarArray[id].name)
      // ...
    }
    .alignItems(HorizontalAlign.Start)
  }
  
  build() {
    Tabs({ barPosition: BarPosition.Start }) {
      ForEach(this.tabBarArray, (tabsItem: NewsTypeModel, index: number) => {
        TabContent() {
          // ...
        }
        // ...
      }, (item: NewsTypeModel) => JSON.stringify(item));
    }
    // ...
    .onAnimationStart((_index: number, targetIndex: number, _event: TabsAnimationEvent) => {
      this.currentIndex = targetIndex;
    })
  }
  ```

#### Smooth Bottom Tab Switching

Incorporate lottie animations into the bottom tab style for smooth redirection. Below shows an example.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/bBZLR38ZQBeJXNNIlwR_Yg/en-us_image_0000002823965197.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=F67CD5665F671B5E69E50BAA232979EEE851C94D1AB6F659464F05C9334D9B88)

- Sequence diagram of the bottom tab redirection
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/y_MVHEiAQF-o0BPqGcg-3g/en-us_image_0000002795565156.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CDEABB8165EEE8105A9162E710E20CDF35DDDA19942B3E59556B685DAD131AE)

- TabBar and Lottie animation integration
  Lottie is an animation library that parses JSON animations exported from Adobe After Effects using the Bodymovin plugin and renders them locally on mobile devices. It allows for interactive animations and is capable of creating dynamic icon effects by integrating touch events with the **TabBar** component.
  Add Lottie.
  ```
  ohpm install @ohos/lottie
  ```
  Prepare Lottie animation resources. You are advised to place them in the **common** folder of the **entry** directory. Resources stored in this module cannot be read using a relative path.
  Import the Lottie module.
  ```
  // Home.ets
  import lottie from '@ohos/lottie';
  import type { AnimationItem } from '@ohos/lottie';
  ```
  Use **RenderingContext** to draw on the [Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvas) component and declare the [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d) variable. Use **RenderingContextSettings** to configure the parameters of the **CanvasRenderingContext2D** object, and set whether antialiasing is enabled for **Canvas**.
  ```
  // Home.ets
  private renderingSettings1: RenderingContextSettings = new RenderingContextSettings(true);
  private canvasRenderingContext1: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.renderingSettings1);
  ```
  Define the API of the required data type and initialize variables. The API must contain the resource path and **CanvasRenderingContext2D**.
  ```
  // Home.ets
  interface TabBarOption {
    index: number;
    text: ResourceStr;
    name: string;
    path: string;
    canvasRenderingContext: CanvasRenderingContext2D;
    lottieItem?: AnimationItem;
    currentBottomIndex?: number;
    currentBreakpoint?: string;
  }
  ```
  Implement the animation playback.
  ```
  // Home.ets
  lottieController(): void {
    if (this.currentBottomIndex === NUM_0) {
      lottie.stop();
      lottie.play(this.tabOption1.name);
    }
    if (this.currentBottomIndex === NUM_1) {
      lottie.stop();
      lottie.play(this.tabOption2.name);
    }
    if (this.currentBottomIndex === NUM_2) {
      lottie.stop();
      lottie.play(this.tabOption3.name);
    }
  }
  ```
  Implement the child component **Canvas** in the **TabBar** component.
  ```
  // Home.ets
  Canvas(tabBarOption.canvasRenderingContext)
    .width($r('app.float.canvas_size'))
    .height($r('app.float.canvas_size'))
    .onReady(() => {
      tabBarOption.canvasRenderingContext.imageSmoothingEnabled = true;
      tabBarOption.canvasRenderingContext.imageSmoothingQuality = 'medium';
      lottie.destroy(tabBarOption.name);
      const item = lottie.loadAnimation({
        container: tabBarOption.canvasRenderingContext,
        renderer: 'canvas',
        loop: false,
        autoplay: false,
        autoSkip: false,
        name: tabBarOption.name,
        path: tabBarOption.path,
      });
      tabBarOption.lottieItem = item;
      item.addEventListener('DOMLoaded', (args: object): void => {
        if (tabBarOption.index === tabBarOption.currentBottomIndex) {
          item.play();
        }
      });
    });
  ```
  Invoke the playback method in the **onAnimationStart** event of the **Tabs** component.
  ```
  // Home.ets
  .onAnimationStart((index: number, targetIndex: number, event: TabsAnimationEvent) => {
    this.currentBottomIndex = targetIndex;
    this.lottieController();
    this.updateTabText(targetIndex);
  })
  ```

#### Pull-Up-to-Load and Pull-Down-to-Refresh

Use **PullToRefresh**, a third-party component, for the pull-down-to-refresh and pull-up-to-load effects. Below shows an example.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/NOqy4NJlTASBhl44kAM1qA/en-us_image_0000002795565148.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=A96AD90B3CBD6DFD3CA79440A244CA67267B97E3035008D152AF8E1D9E98A376)

- Sequence diagram of the pull-down-to-refresh and pull-up-to-load features
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/50ClWfGsT_yC3G4SOesLSg/en-us_image_0000002795405216.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=73519778983D5F95E27723E682C3B898E3288BBC51891406D01EF40339186700)

- PullToRefresh component
  Use **PullToRefresh** to encapsulate the **List** component, bound data object, and custom scroller object, and add the pull-up and pull-down methods. The **lazyForEach** data can be used as the data source. Set **edgeEffect** of the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component to **EdgeEffect.None**.
  Add **PullToRefresh**.
  ```
  ohpm install @ohos/pulltorefresh
  ```
  ```
  import { PullToRefresh } from '@ohos/pulltorefresh/index';
  ```
  Prepare the data source. Take local resources as an example. The resource file is stored in the **resources/rawfile** directory. In actual scenarios, you can obtain the resource file from the Internet.
  ```
  const MOCK_DATA_FILE_ONE_DIR: string =
    uiContext!.getHostContext()!.resourceManager.getStringSync($r('app.string.mock1').id);
  const MOCK_DATA_FILE_TWO_DIR: string =
    uiContext!.getHostContext()!.resourceManager.getStringSync($r('app.string.mock2').id);
  ```
  Contain the **List** component, data object, and scroller object, and add the pull-up and pull-down methods.
  ```
  PullToRefresh({
    data: $newsData,
    scroller: this.scroller,
    customList: () => {
      this.getListView();
    },
    onRefresh: () => {
      return new Promise<string>((resolve, reject) => {
        // ...
        }, NEWS_REFRESH_TIME);
      });
    },
    onLoadMore: () => {
      return new Promise<string>((resolve, reject) => {
        // ...
      });
    },
    customLoad: null,
    customRefresh: null,
  });
  ```

#### Home Page Feed Stream

Use lazy load for quick rendering and smooth sliding of the feed streams on the home page. Below shows an example.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/yeSng0F6Th6kimnXnUK42Q/en-us_image_0000002795565146.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=5014DF2979E945A1EE0650D8B8322F31CC218B2BD7A2C5424D9EB17351563721)

- Lazy load
  In news apps with tens of thousands of data records, lazy load is employed to enhance page response speed by loading long lists incrementally, reducing initial load times and resource consumption.
  Create a data source to load.
  ```
  @State newsData: NewsDataSource = new NewsDataSource();
  ```
  Create a child component.
  ```
  @Component
  struct newsItem {
    // ...
  }
  ```
  Use **LazyForEach** to render child components.
  ```
  List({ space: CommonConstants.LIST_SPACE, scroller: this.scroller }) {
    LazyForEach(this.newsData, (item: NewsData) => {
      ListItem() {
        // eslint-disable-next-line @performance/hp-arkui-use-reusable-component
        newsItem({
          // ...
        });
      }
      // ...
    }, (item: NewsData, index?: number) => item.newsId);
  }
  ```

#### Address Selection Page

Utilize the location service for location functionality and the **AlphabetIndexer** component for initial letter-based search navigation. Below shows an example.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/ku1ns0OIS5-qx27MxGwbMQ/en-us_image_0000002795405214.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=015C230E59B6D9DF644FB35284489044B999043AC7E4448A65F4FD99DC7213A9)

- Sequence diagram of the address selection page
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/5nlLe7YPTnuIS-VsSyhmXA/en-us_image_0000002824005183.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3B6BAF7767174F8A6DABFA6E1D47C1B75753F41FEE47756B0A30CA51AC8DBC4)

- Location service and search bar navigation
  Enable the location service to obtain the current location information and use the **AlphabetIndexer** component to swiftly generate a navigation bar based on city initials.
  API version 9 and later: Apply for ohos.permission.APPROXIMATELY_LOCATION, or apply for both ohos.permission.APPROXIMATELY_LOCATION and ohos.permission.LOCATION. Note that ohos.permission.LOCATION cannot be applied for separately.
  ```
  "requestPermissions": [
    {
      "name": "ohos.permission.APPROXIMATELY_LOCATION",
      "reason": "$string:approximately_location_desc",
      "usedScene": {
        "abilities": [
          "EntryAbility"
        ],
        "when": "always"
      }
    },
    {
      "name": "ohos.permission.LOCATION",
      "reason": "$string:location_desc",
      "usedScene": {
        "abilities": [
          "EntryAbility"
        ],
        "when": "always"
      }
    }
  ],
  ```
  Apply for user security permissions.
  ```
  // Index.ets
  onPageShow(): void {
    abilityAccessCtrl.createAtManager().requestPermissionsFromUser(this.getUIContext().getHostContext(), [
      'ohos.permission.LOCATION', 'ohos.permission.APPROXIMATELY_LOCATION']).then(() => {
      if (this.status) {
        geoLocationManager.getCurrentLocation(locationChange);
        this.status = false;
      }
    }).catch((err: BusinessError) => {
      hilog.error(LOG_DOMAIN, 'Index', `requestPermissionsFromUser fail, code: ${err.code}, message: ${err.message}`);
    });
  }
  ```
  Import the location service.
  ```
  // Index.ets
  import { geoLocationManager } from '@kit.LocationKit';
  ```
  Obtain the current location through reverse geocoding.
  ```
  // Index.ets
  let locationChange: (err: BusinessError, location: geoLocationManager.Location) => void = (err, location) => {
    if (err) {
      hilog.error(LOG_DOMAIN, 'locationChanger: err=', JSON.stringify(err));
    }
    if (location) {
      let reverseGeocodeRequest: geoLocationManager.ReverseGeoCodeRequest = {
        'latitude': location.latitude,
        'longitude': location.longitude,
        'maxItems': CommonConstants.MAX_ITEMS
      };
      const systemLanguage = i18n.System.getSystemLanguage();
      if (systemLanguage.startsWith('en')) {
        reverseGeocodeRequest.locale = 'en';
      }
      geoLocationManager.getAddressesFromLocation(reverseGeocodeRequest, (_err, data) => {
        if (data) {
          hilog.info(LOG_DOMAIN, 'getAddressesFromLocation: data=', JSON.stringify(data));
          if (data[NUM_0].locality !== undefined) {
            if (systemLanguage === 'zh-Hans') {
              AppStorage.setOrCreate('local', data[NUM_0].locality.replace(/"/g, '').slice(NUM_0, NUM_MINUS_1));
              AppStorage.setOrCreate('currentLocal', data[NUM_0].locality.replace(/"/g, '').slice(NUM_0, NUM_MINUS_1));
            } else {
              AppStorage.setOrCreate('local', data[NUM_0].locality.replace(/"/g, ''));
              AppStorage.setOrCreate('currentLocal', data[NUM_0].locality.replace(/"/g, ''));
            }
          }
        }
      });
    }
  };
  ```
  Use the **AlphabetIndexer** component to implement the navigation bar. Use the **onSelect** event to obtain the selected index value, and use the **scrollToIndex()** method of the **Scroller** component to slide to the specified index position.
  ```
  AlphabetIndexer({ arrayValue: TAB_VALUE, selected: this.stabIndex })
    .height(CommonConstants.FULL_PERCENT)
    .selectedColor($r('app.color.alphabet_select_color'))
    .popupColor($r('app.color.alphabet_pop_color'))
    .selectedBackgroundColor($r('app.color.alphabet_selected_bgc'))
    .popupBackground($r('app.color.alphabet_pop_bgc'))
    .popupPosition({ x: $r('app.integer.pop_position_x'), y: $r('app.integer.pop_position_y') })
    .usingPopup(true)
    .selectedFont({ size: $r('app.integer.select_font'), weight: FontWeight.Bolder })
    .popupFont({ size: $r('app.integer.pop_font'), weight: FontWeight.Bolder })
    .alignStyle(IndexerAlign.Right)
    .itemSize(CommonConstants.ITEM_SIZE)
    .onSelect((tabIndex: number) => {
      this.scroller.scrollToIndex(tabIndex);
    });
  ```

#### Sample Code

- Implementing Smooth News Home Page Experience Based on Native Components
