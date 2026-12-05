---
title: "Split-View Layout"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-split-mode
fileName: arkts-navigation-split-mode
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Setting Component Navigation and Page Routing > Component Navigation (Navigation) (Recommended)"
updated: "2026-12-02 11:51:58"
---
# Split-View Layout

[Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) is a container component that provides two layouts: single-column layout and split-view layout. The split-view layout is applicable to wide-screen devices. In this layout, the navigation bar (**navBar**) is always displayed, and the subpage (**NavDestination**) is displayed through the navigation controller (**NavPathStack**). A divider is displayed between the navigation bar and the subpage. You can drag the divider to control the display ratio of the left and right sides. For details about the architecture, see [Navigation Architecture](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-architecture).

#### Available APIs

#### mode

The [mode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#mode9) attribute is used to control the display mode of **Navigation**. Four modes are available: single-column, split, adaptive, and adaptive based on aspect ratio.

**Figure 1** Single-column layout (NavigationMode.Stack)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/49QKKrSOSM27MsUksUIrlg/en-us_image_0000002800108968.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC74C5304D89A54F8ED06E47850DCCF9C289DD15AA7C72593DDF3668D74FA383)

**Figure 2** Split layout (NavigationMode.Split)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/8GIn-oaiRsackqCrJNfovQ/en-us_image_0000002828548865.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F6ED42C6C69B5D8D7BBCE32DC644F04ED4AEAE9A27FD4E5AA8FE154AC0BF017)

**Figure 3** Adaptive layout (NavigationMode.Auto)

**Figure 4** Adaptive layout based on aspect ratio (NavigationMode.AUTO_WITH_ASPECT_RATIO)

#### navBarPosition

[navBarPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navbarposition9) is used to control the position of the navigation bar. When you use navBarPosition to control the position of the navigation bar, the result is affected by the system language. For example, in an LTR language system such as Chinese or English, NavBarPosition.Start means that the navigation bar appears on the left, whereas in an RTL language system such as Arabic, NavBarPosition.Start means that the navigation bar appears on the right. A similar effect also applies to NavBarPosition.End.

**NavBarPosition.Start**

**Figure 5** Layout of NavBarPosition.Start in an LTR language system

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/OuszS-wJQI63MxrziFQO6Q/en-us_image_0000002828668789.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF67DEEFB50B1EB4EEE1B7D7759B2A621845110371C81B736F6D04EF8385C487)

**Figure 6** Layout of NavBarPosition.Start in an RTL language system

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/QdVtYeyURHuMEYq9Zg9fsA/en-us_image_0000002800268910.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=E00FA94ADAD47A4DDB52961DC3FEB0B2EAF74920826709584989CE2230DF94B2)

**NavBarPosition.End**

**Figure 7** Layout of NavBarPosition.End in an LTR language system

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/Z3W5CKp0RwWeH9wfuXOw1A/en-us_image_0000002800108970.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=22F57F86C78904761FF172B4CDB2EE3DEC1C0CC7789CE7E531B3541E47E71901)

**Figure 8** Effect of NavBarPosition.End when the system language is RTL

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/UWVnwhqwTl-aYF3lC10yxg/en-us_image_0000002828548867.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=601150864A96E0920F564C1CBBEF0857FA095E6BC01FBC0542F71A6F080FA08E)

#### enableDragBar

[enableDragBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#enabledragbar14) is used to control whether to display the drag button.

**Figure 9** Effect when enableDragBar is false

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/rKe2DyUqR9S6UB7oYlgQZA/en-us_image_0000002828668791.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=4984D34FEC3AD2B5CDC1B22723BDAC4746A1C0CA37335919F25BB402BD65D707)

**Figure 10** enableDragBar set to true

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/5SNcobJsQBWfRgSyoHmd9A/en-us_image_0000002800268912.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=6488DDCC35CB9E5DA7F6AE9E608A94B33AE5FCB6A8D849BA3E2CEFC3E2EBCEAE)

#### navBarWidth

[navBarWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navbarwidth9) is used to control the width of the navigation bar.

#### navBarWidthRange

[navBarWidthRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navbarwidthrange10) is used to set the adjustable range of the navigation bar width.

#### minContentWidth

[minContentWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#mincontentwidth10) is used to control the minimum width of the column subpage. In split-view mode, there is a divider between the navigation bar and the subpage. Within the adjustable range, you can drag the divider to adjust the display size of the navigation bar and subpage.

#### hideNavBar

[hideNavBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#hidenavbar9) is used to control the display status of the navigation bar. The default value is **false**. If **mode** is set to **NavigationMode.Split** and **hideNavBar** is set to **true**, a single column is displayed.

#### enableModeChangeAnimation

[enableModeChangeAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#enablemodechangeanimation15) is used to control whether to enable the animation for switching between the single-column and split-view modes. This API is enabled by default.

#### splitPlaceholder

[splitPlaceholder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#splitplaceholder20) is used to set the default placeholder page of the content area in split-view mode. In this mode, if there is no page in the stack by default, the content area displays a blank page. You can use this API to set the UI layout of this area.

Note that the placeholder page is displayed only as a UI display page when the stack is empty in split-view mode. The placeholder page is not managed by the route stack and cannot gain focus or respond to events.

#### How to Develop

The following uses a news application to describe how to develop a split-view layout using related APIs.

1. The content of the home page is placed in the navigation bar on the left. The content is a news list. When a user taps a news title, a details page is pushed on the right to display the news.
2. Set a width range for the left navigation bar and a minimum width for the right subpage.

Configured routing table:

```
{
  "routerMap": [
    {
      "name": "NewsDetail",
      "pageSourceFile": "src/main/ets/pages/navigation/splitmode/NewsDetail.ets",
      "buildFunction": "NewsDetailPageBuilder",
      "data": {
        "description": "this is NewsDetail"
      }
    }
  ]
}
```

Subpage code:

```
// Custom parameter type, which is used to pass parameters to the subpage when the page is pushed.
export class NewsItem {
  public title: string;
  public overview: string;
  public content: string;

  constructor(title: string, overview: string, content: string) {
    this.title = title;
    this.overview = overview;
    this.content = content;
  }
}

@Builder
export function NewsDetailPageBuilder() {
  NewsDetail()
}

@Component
struct NewsDetail {
  @State title: string = '';
  @State content: string = '';

  build() {
    NavDestination() {
      Column() {
        Text(this.content)
      }
    }
    .title(this.title)
    .backgroundColor('#fff6e3c8')
    .onReady((ctx: NavDestinationContext) => {
      // Obtain the passed page parameters via the onReady lifecycle.
      let param = ctx.pathInfo.param as NewsItem;
      this.title = param?.title;
      this.content = param?.content;
    })
  }
}
```

Home page code:

```
import { NewsItem } from './NewsDetail'

@Component
struct NewsHome {
  private newsItemArray: Array<NewsItem> = [];
  private stack: NavPathStack | undefined = undefined;

  aboutToAppear(): void {
    // The process of obtaining news from the network is omitted here.
    for (let i = 0; i < 50; i++) {
      this.newsItemArray.push(new NewsItem(`Title${i + 1}`, `Abstract${i + 1}`, `Details${i + 1}`))
    }
    let info = this.queryNavigationInfo();
    this.stack = info?.pathStack;
  }

  build() {
    List() {
      ForEach(this.newsItemArray, (item: NewsItem, index: number) => {
        ListItem() {
          Column() {
            Text(`${item.title}`).margin(15).fontSize(25).fontColor(Color.Black)
            Text(`${item.overview}`).fontSize(13).fontColor(Color.Gray)
          }.margin({bottom: 15}).backgroundColor('#eeeeee').width('100%')
          .borderRadius(15).height(120).onClick(() => {
            // When a user taps a news label, a NavDestination page is pushed to the right subpage to display the news details.
            this.stack?.pushPath({name: 'NewsDetail', param: item})
          })
        }.width('100%')
      }, (item: NewsItem, index: number) => {
        return item.title;
      })
    }.width('100%').height('100%').padding(15)
  }
}

@Entry
@Component
struct Index {
  private stack: NavPathStack = new NavPathStack();
  @State navWidth: number = 100;

  build() {
    RelativeContainer() {
      Navigation(this.stack) {
        NewsHome().width('100%').height('100%')
      }
      .mode(NavigationMode.Split)
      .enableDragBar(true)
      .hideNavBar(false)
      .navBarWidthRange([100, 700]) // Set the width range of the navigation bar.
      .minContentWidth(100) // Set the minimum width of the subpage.
      .hideTitleBar(true)
      .hideToolBar(true)
      .height('100%')
      .width(`${this.navWidth}%`)
      .alignRules({
        top: { anchor: '__container__', align: VerticalAlign.Top },
        left: { anchor: '__container__', align: HorizontalAlign.Start }
      })
    }
  }
}
```

**Figure 11** Running effect
