---
title: "智能表如何适配智慧手势"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1026
fileName: faqs-arkui-1026
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:34"
---
# 智能表如何适配智慧手势

#### 问题现象

智慧手势是智能穿戴设备除屏幕交互、表冠交互和按键交互外的独特感知交互方式，应用如何进行适配？

#### 效果预览

1. 佩戴智能表，开启智慧手势识别开关：设置-手势-智慧手势识别。打开应用：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/niReUCi1SsiEZjFYTWA3wg/zh-cn_image_0000002658804083.png?HW-CC-KV=V1&HW-CC-Date=20261205T121431Z&HW-CC-Expire=31536000000&HW-CC-Sign=75AF9C212E90778980EED137C85715BB2829C1A591D039AFF36C2F9A10FD5A12)
2. 捏合确认，第一个按钮文字变为“Confirmed”：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/X1_TH83cQDyD2llhcT3gUQ/zh-cn_image_0000002628564720.png?HW-CC-KV=V1&HW-CC-Date=20261205T121431Z&HW-CC-Expire=31536000000&HW-CC-Sign=83209B698C771FBA7D7B5F2D1AF8763A41645FFFF0637D78B9CA737113815042)
3. 滑动切焦，焦点从第一个按钮切换到第二个按钮：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/oyYYumzFR0CnT699mlPBCQ/zh-cn_image_0000002658924027.png?HW-CC-KV=V1&HW-CC-Date=20261205T121431Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A52455DDF7A788BD95C6D946A5DF23D4749853254C720676C3951160F3BCE4D)
4. 捏合确认，第二个按钮文字变为“Confirmed”：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/1NDLDrEPQwiKtcRrrNmUyw/zh-cn_image_0000002628404816.png?HW-CC-KV=V1&HW-CC-Date=20261205T121431Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D530C65DB17925B90D7C2D7D2216A5DF6E1A74C62476BAB3439F931566027F7)

#### 背景知识

- 使用智慧手势功能要确保设备上的智慧手势识别开关已打开。
- 手势类型包括捏合确认和滑动切焦。捏合确认会触发组件的onKeyEvent事件，KeyCode为KEYCODE_ENTER，type为KeyType.Down。滑动切焦会分别触发失焦组件和获焦组件的onBlur和onFocus事件。

#### 解决方案

1. 使用activate激活当前界面的焦点激活态。
  ```
  aboutToAppear(): void {
    this.getUIContext().getFocusController().activate(true, false);
  }
  ```
2. 激活焦点激活态后，可调用requestFocus方法使目标组件获得焦点，随后手势操作方可生效。
  ```
  onDidBuild(): void {
    try {
      // register a button to get focus by default.
      this.getUIContext().getFocusController().requestFocus('btn1');
    } catch (error) {
      console.error(`requestFocus function error. Code is ${error.code}, message is ${error.message}.`);
    }
  }
  ```
3. 捏合确认会触发组件的onKeyEvent事件，KeyCode为KEYCODE_ENTER，type为KeyType.Down，应用可以在该条件触发后进行功能执行。
  ```
  .onKeyEvent((event: KeyEvent) => {
    if (event.keyCode === KeyCode.KEYCODE_ENTER && event.type === KeyType.Down) {
      // Trigger the pinching gesture
      this.oneButton1Text = 'Confirmed';
    }
  });
  ```
4. 滑动切焦会分别触发失焦组件和获焦组件的onBlur和onFocus事件，应用可以在该条件触发后进行功能执行。
  ```
  .onFocus(() => {
    this.oneButton1Text = 'One';
    this.oneButton2Text = 'Two';
  })
  .onBlur(() => {
    this.oneButton1Text = 'One';
  })
  ```
5. 退出页面时，设置当前界面的焦点激活态为false，退出焦点激活态。
  ```
  aboutToDisappear(): void {
    this.getUIContext().getFocusController().activate(false);
  }
  ```

完整示例参考如下：

```
import { KeyCode } from '@kit.InputKit';
import { ColorMetrics, LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  @State oneButton1Text: string = 'One';
  @State oneButton2Text: string = 'Two';

  aboutToAppear(): void {
    this.getUIContext().getFocusController().activate(true, false);
  }

  onDidBuild(): void {
    try {
      // register a button to get focus by default.
      this.getUIContext().getFocusController().requestFocus('btn1');
    } catch (error) {
      console.error(`requestFocus function error. Code is ${error.code}, message is ${error.message}.`);
    }
  }

  aboutToDisappear(): void {
    this.getUIContext().getFocusController().activate(false);
  }

  build() {
    NavDestination() {
      Scroll() {
        Column({ space: 20 }) {
          Button(this.oneButton1Text)
            .width(165)
            .height(40)
            .focusBox({
              margin: LengthMetrics.px(10),
              strokeColor: ColorMetrics.rgba(255, 255, 255),
              strokeWidth: LengthMetrics.px(5)
            })
            .defaultFocus(true)
            .id('btn1')

            .onFocus(() => {
              this.oneButton1Text = 'One';
              this.oneButton2Text = 'Two';
            })
            .onBlur(() => {
              this.oneButton1Text = 'One';
            })
            .onKeyEvent((event: KeyEvent) => {
              if (event.keyCode === KeyCode.KEYCODE_ENTER && event.type === KeyType.Down) {
                // Trigger the pinching gesture
                this.oneButton1Text = 'Confirmed';
              }
            });
          Button(this.oneButton2Text)
            .width(165)
            .height(40)
            .focusBox({
              margin: LengthMetrics.px(10),
              strokeColor: ColorMetrics.rgba(255, 255, 255),
              strokeWidth: LengthMetrics.px(5)
            })
            .onFocus(() => {
              this.oneButton1Text = 'One';
              this.oneButton2Text = 'Two';
            })
            .onBlur(() => {
              this.oneButton2Text = 'Two';
            })
            .onKeyEvent((event: KeyEvent) => {
              if (event.keyCode === KeyCode.KEYCODE_ENTER && event.type === KeyType.Down) {
                // Trigger the pinching gesture
                this.oneButton2Text = 'Confirmed';
              }
            });

        }
        .alignItems(HorizontalAlign.Center)
        .justifyContent(FlexAlign.Center)
        .width('100%')
        .height('100%');
      };
    }
    .hideTitleBar(true)
    .width('100%')
    .height('100%');
  }
}
```
