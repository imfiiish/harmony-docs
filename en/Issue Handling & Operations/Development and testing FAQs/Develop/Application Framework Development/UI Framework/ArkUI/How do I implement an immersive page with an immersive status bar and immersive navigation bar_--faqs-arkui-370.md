---
title: "How do I implement an immersive page with an immersive status bar and immersive navigation bar?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-370
fileName: faqs-arkui-370
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# How do I implement an immersive page with an immersive status bar and immersive navigation bar?

**Answer**

Immersive page development consists of the following two steps:

1. Implement the immersive effect.
  - Solution 1: Use setWindowLayoutFullScreen() to set the window to the full-screen mode.
    ```
    import { UIAbility } from '@kit.AbilityKit';
    import { window } from '@kit.ArkUI';
    import { BusinessError } from '@kit.BasicServicesKit';
    
    
    export default class EntryAbility extends UIAbility {
      onWindowStageCreate(windowStage: window.WindowStage) {
        // 1.Get the main window of the application.
        let windowClass: window.Window | undefined = undefined;
        windowStage.getMainWindow().then(windowClass => {
          console.info('Succeeded in obtaining the main window. Data: ' + JSON.stringify(windowClass));
          // 2.Set the window to full screen to achieve immersive effects.
          windowClass.setWindowLayoutFullScreen(true).then(() => {
            console.info('Succeeded in setting the window layout to full-screen mode.');
          }).catch((e: BusinessError) => {
            console.error('Failed to set the window layout to full-screen mode. Cause:' + JSON.stringify(e));
          })
        }).catch((err: BusinessError) => {
          console.error('Failed to obtain the main window. Cause: ' + JSON.stringify(err));
        })
        // 3.Load the corresponding target page for the immersive window.
        windowStage.loadContent("pages/Index", (err) => {
          if (err.code) {
            console.error('Failed to load the content. Cause:' + JSON.stringify(err));
            return;
          }
          console.info('Succeeded in loading the content.');
        });
      }
    };
    ```
  - Solution 2: Set the expandSafeArea attribute of the target component to expand its safe area to the status bar and navigation bar.
    ```
    @Entry
    @Component
    struct Example {
      build() {
        Column() {
          Row() {
            Text('Top Row')
              .fontSize(40)
              .textAlign(TextAlign.Center)
              .width('100%')
          }
          .backgroundColor('#F08080')
          // Set the top drawing to extend to the status bar
          .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP])
    
    
          Row() {
            Text('ROW2')
              .fontSize(40)
          }
          .backgroundColor(Color.Orange)
          .padding(20)
    
    
          Row() {
            Text('ROW3')
              .fontSize(40)
          }
          .backgroundColor(Color.Orange)
          .padding(20)
    
    
          Row() {
            Text('ROW4')
              .fontSize(40)
          }
          .backgroundColor(Color.Orange)
          .padding(20)
    
    
          Row() {
            Text('ROW5')
              .fontSize(40)
          }
          .backgroundColor(Color.Orange)
          .padding(20)
    
    
          Row() {
            Text('Bottom Row')
              .fontSize(40)
              .textAlign(TextAlign.Center)
              .width('100%')
          }
          .backgroundColor(Color.Orange)
          // Set the bottom drawing to extend to the navigation bar
          .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.BOTTOM])
        }
        .width('100%')
        .height('100%')
        .alignItems(HorizontalAlign.Center)
        .backgroundColor('#008000')
        .justifyContent(FlexAlign.SpaceBetween)
      }
    }
    ```
2. Handle the adaptation between the avoid area and page content.
  The avoid area itself contains content, such as system information like the battery level and time in the status bar, or involves gesture interactions, such as touching or swiping up in the navigation bar. With implementation of the immersive page, issues may arise in the avoid area, such as UI element blocking, visual inconsistencies, and interaction conflicts. To address these issues, you can choose from the following methods for adaptation:
  - Use setWindowSystemBarEnable() or setSpecificSystemBarEnabled() to set whether to show the status bar and navigation bar.
  - Use setWindowSystemBarProperties() to set the properties of the status bar and navigation bar.
  - Use getWindowAvoidArea() to obtain the height of the avoid area, and then adjust the top and bottom padding of your application page accordingly to prevent overlap with the status bar and navigation bar.
  - Use getCutoutInfo() to obtain the width, height, and position of the notch, and then adjust the margins of your UI elements to avoid the notch.
  - Use getWindowAvoidArea() if dynamic adjustment is required.

**Reference**

[Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive)
