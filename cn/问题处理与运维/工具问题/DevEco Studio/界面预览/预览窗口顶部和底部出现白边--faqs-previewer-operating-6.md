---
title: "预览窗口顶部和底部出现白边"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-previewer-operating-6
fileName: faqs-previewer-operating-6
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 界面预览"
updated: "2026-10-27 03:14:39"
---
# 预览窗口顶部和底部出现白边

**问题现象**

预览窗口顶部和底部出现白边。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/7j8qQIJlSGK2iM9dj4wQXA/zh-cn_image_0000002654837771.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=89D19860941941BE1228BE6F71FC69810FE30C43F2AC2A9528444187ACBB3061)

**解决措施**

这是应用了沉浸式的特性，在沉浸式布局中，状态栏和导航条区域称为避让区，其余区域称为安全区。在默认情况下，开发者的组件被布局在安全区内。如果开发者希望将页面布局应用到全屏窗口，可以采用如下两种方式：

- 方法一：预览场景下，使用expandSafeArea()扩展安全区域属性。
  ```
  // Index.ets
  @Entry
  @Component
  struct Index {
    @State message: string = 'Hello World';
  
  
    build() {
      RelativeContainer() {
        Text(this.message)
          .id('HelloWorld')
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .alignRules({
            center: { anchor: '__container__', align: VerticalAlign.Center },
            middle: { anchor: '__container__', align: HorizontalAlign.Center }
          })
      }
      .height('100%')
      .width('100%')
      .backgroundColor('#008000')
      .expandSafeArea([SafeAreaType.SYSTEM])
    }
  }
  ```

- 方法二：预览调试时，调用setWindowLayoutFullScreen()接口设置窗口全屏。
  ```
  // EntryAbility.ets
  onWindowStageCreate(windowStage: window.WindowStage): void {
    // Main window is created, set main page for this ability
    hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onWindowStageCreate');
    windowStage.loadContent('pages/Index', (err) => {
      // ...
    });
    windowStage.getMainWindow((err, data) => {
      if (!err.code) {
        data.setWindowLayoutFullScreen(true)
      }
    });
  }
  ```

**参考链接**

[开发应用沉浸式效果](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-develop-apply-immersive-effects)
