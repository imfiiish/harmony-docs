---
title: "Navigation分栏开发"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-navigation-split-mode
fileName: arkts-navigation-split-mode
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (ArkTS声明式开发范式) > 设置组件导航和页面路由 > 组件导航(Navigation) (推荐)"
updated: "2026-11-30 07:12:51"
---
# Navigation分栏开发

[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)作为一个容器组件，提供了两种布局样式：单栏布局、分栏布局。分栏布局一般适用于宽屏设备，在分栏布局下，导航栏（navBar）会固定显示， 子页面（NavDestination）通过导航控制器（NavPathStack）切换显示， 在导航栏和子页面之间有一条分割线， 可以通过分割线拖拽控制左右显示的比例。架构图详见[Navigation基础架构介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-navigation-architecture)。

#### 分栏相关接口介绍

#### mode

[mode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#mode9)属性用于控制Navigation的显示模式，有四种模式：单栏，分栏，自适应，根据高宽比自适应。

**图1** 单栏（NavigationMode.Stack）效果

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/wmg8nN6oTpaM97P_l5sAjg/zh-cn_image_0000002826511091.png?HW-CC-KV=V1&HW-CC-Date=20261205T121141Z&HW-CC-Expire=31536000000&HW-CC-Sign=4169134291AA634417FD1ECE75F51826757DCBFCC3BC5790E81DB5B7328B14A6)

**图2** 分栏（NavigationMode.Split）效果

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/iUxsQjxbSf6o-WZcW7uBiA/zh-cn_image_0000002798151094.png?HW-CC-KV=V1&HW-CC-Date=20261205T121141Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E90F91BC5624BBA691638B2EC3F7D9D1C32BE7A9013F6400D06BF7EAD672605)

**图3** 自适应（NavigationMode.Auto）效果

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/dn8Y5-ndRrigM695IvZpnQ/zh-cn_image_0000002797991164.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121141Z&HW-CC-Expire=31536000000&HW-CC-Sign=591544B9B4CD4BA636E4459A62B90BF20055B8725433ECEA482051F3F64E0E03)

**图4** 根据高宽比自适应（NavigationMode.AUTO_WITH_ASPECT_RATIO）效果

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/STzUXPLjQRaZLLTYqEIqgg/zh-cn_image_0000002826631035.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121141Z&HW-CC-Expire=31536000000&HW-CC-Sign=03A5080742D3218ADE7000110ED8DDED60616ACB6240B05DD9E0750B7223FBA9)

#### navBarPosition

[navBarPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#navbarposition9)用于控制导航栏显示的位置，用navBarPosition控制导航栏显示位置时，会被系统语言所影响。比如，在以汉语、英语为代表的LTR语言体系下，NavBarPosition.Start指代的是导航栏出现在左侧，而在以阿拉伯语为代表的RTL语言体系下，NavBarPosition.Start则指代导航栏出现在右侧。类似的效果也出现在NavBarPosition.End上。

**NavBarPosition.Start**

**图5** 系统语言为LTR时NavBarPosition.Start效果

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/5Yglf5jkT4220jwA3KlPyA/zh-cn_image_0000002826511093.png?HW-CC-KV=V1&HW-CC-Date=20261205T121141Z&HW-CC-Expire=31536000000&HW-CC-Sign=B33DB02ACC95F6BB5A3D6F6C97BE47772F99FBB8406216706F78025B4C4D66B9)

**图6** 系统语言为RTL时NavBarPosition.Start效果

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/f3cillP1Qzq8ffiqviHnOw/zh-cn_image_0000002798151096.png?HW-CC-KV=V1&HW-CC-Date=20261205T121141Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A0E81E06EAC41F3449618C4CE14822823C5125CC0721E57CF595EAEB5C9008C)

**NavBarPosition.End**

**图7** 系统语言为LTR时NavBarPosition.End效果

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/vEFSqEGLQbO1fBDgydmjiA/zh-cn_image_0000002797991166.png?HW-CC-KV=V1&HW-CC-Date=20261205T121141Z&HW-CC-Expire=31536000000&HW-CC-Sign=326960DBCAB09DF2E62D1D032245AA9521BB7092A7D7304F99CE9ADFC1ED9F27)

**图8** 系统语言为RTL时NavBarPosition.End效果

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/eOE54g0pTBGinHAJkkI9aQ/zh-cn_image_0000002826631037.png?HW-CC-KV=V1&HW-CC-Date=20261205T121141Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4E7B5410A03A71E3609721E31AB55C3AAD679A49503B7245354A2D9E59E9A72)

#### enableDragBar

[enableDragBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#enabledragbar14)用于控制是否显示分栏的拖动按钮。

**图9** enableDragBar为false效果

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/PaM5VH6QQ_e935n761ZM_A/zh-cn_image_0000002826511095.png?HW-CC-KV=V1&HW-CC-Date=20261205T121141Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EBC01FB33BC2B4F76CC45F81A130FD7A0109043DC7B9C77811679282709EE96)

**图10** enableDragBar为true

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/r9IFN2FLTOKT-7MRWvJLaw/zh-cn_image_0000002798151098.png?HW-CC-KV=V1&HW-CC-Date=20261205T121141Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D23FBABEDFD7DADE5FDE7F0C0E1A99EDDC16B0883CB1B18DB8B8F24A1123F79)

#### navBarWidth

[navBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#navbarwidth9)用于控制导航栏的宽度。

#### navBarWidthRange

[navBarWidthRange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#navbarwidthrange10)用于设置导航栏宽度可调整的范围。

#### minContentWidth

[minContentWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#mincontentwidth10)用于控制分栏子页的最小宽度；分栏模式导航栏和子页中间会有一个分割线，在可调范围内，用户可以通过拖动分割线来调整导航栏和子页的显示大小。

#### hideNavBar

[hideNavBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#hidenavbar9)用于控制导航栏的显示状态，默认值为false。如果同时将mode配置为NavigationMode.Split且hideNavBar设置为true，则实际效果会显示为单栏。

#### enableModeChangeAnimation

[enableModeChangeAnimation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#enablemodechangeanimation15)用于控制是否开启单双栏切换的动画，默认开启。

#### splitPlaceholder

[splitPlaceholder](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#splitplaceholder20)用于设置分栏模式下内容区的默认占位页。分栏模式在默认情况下，栈中没有页面时内容区展示空白，可使用此接口设置此区域的UI布局。

需要注意的是，占位页仅作为UI展示页，仅分栏模式空栈的情况下才展示，不受路由栈管理也不可获焦和响应事件。

#### 分栏开发示例

以开发一个新闻app的demo来演示如何使用Navigation分栏相关接口。

1. 新闻主页内容会放到左侧NavBar中，其中内容是一个新闻列表，用户点击每一条新闻标题时，右边会push一个详情页，用来展示新闻的信息。
2. 给左侧NavBar设置一个宽度范围，右侧子页区域也设置一个最小宽度。

配置的路由表：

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

子页代码：

```
// 自定义的参数类型，用于在push页面时给子页传递参数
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
      // 在onReady生命周期拿到传来的页面参数
      let param = ctx.pathInfo.param as NewsItem;
      this.title = param?.title;
      this.content = param?.content;
    })
  }
}
```

主页代码：

```
import { NewsItem } from './NewsDetail'

@Component
struct NewsHome {
  private newsItemArray: Array<NewsItem> = [];
  private stack: NavPathStack | undefined = undefined;

  aboutToAppear(): void {
    // 这里省略了从网络获取新闻信息的过程
    for (let i = 0; i < 50; i++) {
      this.newsItemArray.push(new NewsItem(`新闻标题${i + 1}`, `新闻概述${i + 1}`, `新闻详情${i + 1}`))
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
            // 用户点击某一个新闻标签时，就在右侧子页区域push一个NavDestination页面，用来展示新闻详情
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
      .navBarWidthRange([100, 700]) // 指定NavBar区域的宽度范围
      .minContentWidth(100) // 指定子页区域的最小宽度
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

**图11** 运行效果

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/NEtxkZyvQXeuqlGN4_0khw/zh-cn_image_0000002797991168.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121141Z&HW-CC-Expire=31536000000&HW-CC-Sign=124F1FF713586A9A63A059B6AFCDAD8139D4B53C261ABD6B478CC3402F23A3F2)
