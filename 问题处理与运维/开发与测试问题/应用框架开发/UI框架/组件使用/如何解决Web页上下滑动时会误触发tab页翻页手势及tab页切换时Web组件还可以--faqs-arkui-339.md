---
title: "如何解决Web页上下滑动时会误触发tab页翻页手势及tab页切换时Web组件还可以上下滚动问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-339
fileName: faqs-arkui-339
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:42"
---
# 如何解决Web页上下滑动时会误触发tab页翻页手势及tab页切换时Web组件还可以上下滚动问题

**问题现象**

Tabs组件嵌套Web组件在滚动场景中可能出现以下问题：

1. 在Web页面上下滑动时，可能会误触发标签页的翻页手势。
2. 切换tab页时，Web组件仍可上下滚动。

**解决措施**

1. 可以通过给Web组件设置嵌套滚动nestedScroll属性解决。
2. 可以通过给Web组件设置网页是否允许滚动setScrollable属性解决。

示例代码如下：

```
import { webview } from '@kit.ArkWeb';

@Component
@Entry
struct TabWebScroll {
  @State isScrollEnabled: boolean = true; // Control the sliding page for page switching
  private tabsController = new TabsController();
  private currentIndex: number = 0;// Track currently active tab index
  private webviewController: webview.WebviewController = new webview.WebviewController();

  build() {
    Tabs({ barPosition: BarPosition.End, controller: this.tabsController }) {
      TabContent() {
        Web({ src: 'https://developer.huawei.com/consumer/cn/', controller: this.webviewController })
          .nestedScroll({
            // Set nested scrolling
            scrollForward: NestedScrollMode.PARENT_FIRST,
            scrollBackward: NestedScrollMode.SELF_FIRST
          })
      }
      .tabBar(this.tabBuilder('home page', 0))

      TabContent() {
        Column() {
          Text('find')
        }
        .width('100%')
        .height('100%')
      }
      .tabBar(this.tabBuilder('find', 1))

      TabContent() {
        Column() {
          Text('recommend')
        }
        .width('100%')
        .height('100%')
      }
      .tabBar(this.tabBuilder('recommend', 2))

      TabContent() {
        Column() {
          Text('my')
        }
        .width('100%')
        .height('100%')
      }
      .tabBar(this.tabBuilder('my', 3))
    }
    .onChange((index: number) => {
      this.currentIndex = index;
    })
    .scrollable(this.isScrollEnabled)
    .onAnimationEnd(() => {
      // Trigger this callback when the animation ends, and set the web component to slide
      this.webviewController?.setScrollable(true);
    })
    .onGestureSwipe(() => {
      // During the sliding process on the page, this callback is triggered frame by frame. When switching between tab pages, the web page cannot slide up or down
      this.webviewController?.setScrollable(false);
    })
  }

  @Builder
  tabBuilder(title: string, targetIndex: number) {
    Column() {
      Text(title)
        .fontColor(this.currentIndex === targetIndex ? '#1698CE' : '#6B6B6B')
    }
    .width('100%')
    .height(50)
    .justifyContent(FlexAlign.Center)
  }
}
```
