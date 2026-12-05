---
title: "How do I resolve the white stripes appearing at the top and bottom of the preview window?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-previewer-operating-6
fileName: faqs-previewer-operating-6
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Preview"
updated: "2026-05-15 01:46:23"
---
# How do I resolve the white stripes appearing at the top and bottom of the preview window?

**Symptom**

How do I resolve the white stripes appearing at the top and bottom of the preview window?

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/RlezPeesRpWEW0LCJHRlsg/en-us_image_0000002229603709.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=62589D6F9A855111507B6D415706BB3D2F25132A012826B54B60D812BA63D33F)

**Solution**

White stripes appear because the application is set to immersive mode, where the status bar and navigation bar are located in the avoid area, and the components you develop are located in the safe area (beyond the avoid area). If you want to set the page layout to the full screen mode, use either of the following methods:

- Method 1: In the preview scenario, use expandSafeArea() to extend the safe area.
  ```
  //Index.ets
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

- Method 2: During preview debugging, call setWindowLayoutFullScreen() to set the window to full screen mode.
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

**Reference**

[Immersive Effect Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-develop-apply-immersive-effects)
