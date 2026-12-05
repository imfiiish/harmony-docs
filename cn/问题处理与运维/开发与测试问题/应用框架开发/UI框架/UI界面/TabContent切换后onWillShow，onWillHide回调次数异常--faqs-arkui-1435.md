---
title: "TabContent切换后onWillShow，onWillHide回调次数异常"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1435
fileName: faqs-arkui-1435
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:13"
---
# TabContent切换后onWillShow，onWillHide回调次数异常

#### 问题现象

Tabs组件中TabContent切换时，onWillShow，onWillHide均会回调两次。

问题代码示例参考如下：

```
@Entry
@Component
struct Index {
  private controller: TabsController = new TabsController();
  @State currentPageId: number = 0;

  build() {
    Column() {
      Tabs({ controller: this.controller }) {
        // Home
        TabContent() {
          Text('首页');
        }.tabBar('首页')
        .onWillShow(() => {
          console.info('MinePage onWillShow');
        })
        .onWillHide(() => {
          console.info('MinePage onPause');
        });

        // mine
        TabContent() {
          Text('我的');
        }.tabBar('我的');
      }
      .onTabBarClick((index: number) => {
        this.currentPageId = index;
        this.controller.changeIndex(index);
      })
      .animationMode(AnimationMode.NO_ANIMATION) // 关闭切换动画
      .edgeEffect(EdgeEffect.None)
      .scrollable(false);
    }.height('100%').width('100%');
  }
}
```

重复回调日志：

```
11-21 16:28:13.573   2054-2054     A03d00/JSAPP                    com.example.tmp_demo  I     MinePage onWillShow
11-21 16:28:20.028   2054-2054     A03d00/JSAPP                    com.example.tmp_demo  I     MinePage onPause
11-21 16:28:20.028   2054-2054     A03d00/JSAPP                    com.example.tmp_demo  I     MinePage onPause
11-21 16:28:21.000   2054-2054     A03d00/JSAPP                    com.example.tmp_demo  I     MinePage onWillShow
11-21 16:28:21.000   2054-2054     A03d00/JSAPP                    com.example.tmp_demo  I     MinePage onWillShow
```

#### 解决方案

Tabs组件点击页签后即可切换TabContent并触发对应的onWillShow，onWillHide，在[onTabBarClick](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#ontabbarclick10)中使用[changeIndex](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#changeindex)方法后使得TabContent跳转了两次，因而触发了两次onWillShow或onWillHide方法。

在onTabBarClick方法中删去语句this.controller.changeIndex(index)即可。使用自定义TabBar的情况下才需要点击后使用TabsController控制Tabs切换。
