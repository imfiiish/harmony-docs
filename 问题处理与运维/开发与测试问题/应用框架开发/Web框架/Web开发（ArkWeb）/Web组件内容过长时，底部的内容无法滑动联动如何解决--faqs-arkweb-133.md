---
title: "Web组件内容过长时，底部的内容无法滑动联动如何解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-133
fileName: faqs-arkweb-133
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb）"
updated: "2026-10-27 10:01:34"
---
# Web组件内容过长时，底部的内容无法滑动联动如何解决

#### 问题现象

当Web组件内容过长时，出现了布局问题，底部固定栏文字超出屏幕范围并被截断，该如何解决？

问题效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/xGRHA9Y6SYyYZuK_TPvEPg/zh-cn_image_0000002628899132.png?HW-CC-KV=V1&HW-CC-Date=20261205T121436Z&HW-CC-Expire=31536000000&HW-CC-Sign=B833339EA3930AB95B4B6FCF0CD2FEA08D940F6EC484B6086B713BAA52FB298F)

示例代码：

```
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct WebScroll {
  controller: webview.WebviewController = new webview.WebviewController();
  private scrollerForScroll: Scroller = new Scroller();

  build() {
    Column() {
      Text('标题');
      Scroll(this.scrollerForScroll) {
        Column() {
          Text('下面是Web组件');
          Web({ src: 'https://developer.huawei.com/consumer/', controller: this.controller })
            .height('100%');
          Text('文字1');
          Text('文字2');
          Text('文字3');
        };
      }
      .scrollBar(BarState.Off)
      .scrollable(ScrollDirection.Vertical);

      Text('底部固定栏');
    };
  }
}
```

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/t4h5TP86Q8aKgF3RHoGaDA/zh-cn_image_0000002659138401.png?HW-CC-KV=V1&HW-CC-Date=20261205T121436Z&HW-CC-Expire=31536000000&HW-CC-Sign=411C9DD0DC1B93977D3B875C1B7E9A82B16B2E04B3BE3C863BAC5FEE90F54657)

#### 背景知识

- Scroll：可滚动的容器组件，当子组件的布局尺寸超过父组件的尺寸时，内容可以滚动。
- Web：提供具有网页显示能力的Web组件。
- layoutWeight：设置组件的布局权重，使组件在父容器（Row/Column/Flex）的主轴方向按照权重分配尺寸。

#### 问题定位

针对布局问题，首先分析组件的层级结构：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/jj8bhl_LQa6p8Wmz2Pt2QQ/zh-cn_image_0000002629059050.png?HW-CC-KV=V1&HW-CC-Date=20261205T121436Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5A4893CD1E0244AF91554AB93E172D3D5C1CC21D611B091EE9E2E3733E1840A)

当未指定高度时，Column、Scroll组件的默认高度、宽度均是100%。

#### 分析结论

Scroll组件和标题文字已经占据了全部屏幕内容控件，导致底部固定栏文字的位置超过了屏幕内容区域范围，扩展到屏幕底部安全区域。

#### 修改建议

layoutWeight属性可以实现高度自适应效果，如果父容器尺寸确定时，设置了layoutWeight属性且layoutWeight属性生效值大于0的子元素会从主轴剩余空间中按照各自所设置的权重占比分配尺寸，忽略元素本身尺寸设置，自适应占满剩余空间。将Scroll组件设置layoutWeight(1)即可自适应高度解决此问题。

示例代码：

```
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct WebScroll {
  controller: WebviewController = new webview.WebviewController();
  private scrollerForScroll: Scroller = new Scroller();

  build() {
    Column() {
      Text('标题');
      Scroll(this.scrollerForScroll) {
        Column() {
          Text('下面是Web组件');
          Web({ src: 'www.example.com', controller: this.controller })
            .nestedScroll({ scrollForward: NestedScrollMode.SELF_FIRST, scrollBackward: NestedScrollMode.PARENT_FIRST })
            .height('100%')
            .fileAccess(false)
            .geolocationAccess(false);
          Text('文字1');
          Text('文字2');
          Text('文字3');
        };
      }
      .scrollBar(BarState.Off)
      .layoutWeight(1)
      .scrollable(ScrollDirection.Vertical);

      Text('底部固定栏');
    };
  }
}
```
