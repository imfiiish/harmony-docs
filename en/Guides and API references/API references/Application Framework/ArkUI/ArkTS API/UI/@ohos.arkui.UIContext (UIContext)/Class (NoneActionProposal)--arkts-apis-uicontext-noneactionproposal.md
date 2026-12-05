---
title: "Class (NoneActionProposal)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-noneactionproposal
fileName: arkts-apis-uicontext-noneactionproposal
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > @ohos.arkui.UIContext (UIContext)"
updated: "2026-12-02 12:00:20"
---
# Class (NoneActionProposal)

Smart gesture no-action handling. When dynamically customizing smart gesture behavior through the [registerMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-smartgesturecontroller#registermonitor) API, setting **selectedProposal** of the return value [Class (GestureHandlingResolution)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-gesturehandlingresolution) to an object of this type will not trigger any action.

**Since**: 26.0.0

#### constructor

constructor()

Constructor of smart gesture no-action handling.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example**

This example implements customizing the smart gesture action handling to smart gesture no-action handling in the smart gesture listening callback. For the complete example, see [Example 1: Enabling Smart Gestures and Customizing Action Handling](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-smartgesturecontroller#example-1-enabling-smart-gestures-and-customizing-action-handling).

```
import {
  BaseGestureHandlingProposal,
  GestureHandlingResolution,
  NoneActionProposal,
} from '@kit.ArkUI';

@Entry
@Component
struct SmartGestureControllerExample {
  private controller = this.getUIContext().getSmartGestureController();
  private smartGestureMonitor = (proposal: BaseGestureHandlingProposal) => {
    let result = new GestureHandlingResolution(true);
    let noneProposal = new NoneActionProposal();
    result.selectedProposal = noneProposal;
    return result;
  };

  aboutToAppear(): void {
    this.controller.enableSmartTapAndSlideGestures(true);
    this.controller.registerMonitor(this.smartGestureMonitor);
  }

  aboutToDisappear(): void {
    this.controller.clearMonitors();
    this.controller.enableSmartTapAndSlideGestures(false);
  }

  build() {
    Scroll() {
      Column({ space: 12 }) {
        Text('Text component 1')
          .id('target_text1')
          .fontSize(18)
          .width('100%')
          .padding(12)
          .borderRadius(10)
          .borderWidth(1)
          .smartGestureShortcut({ action: GestureShortcut.PRIMARY, enabled: true, selectable: true })
          .onClick(() => {
            console.info('smartGesture click is triggered');
          })
        Text('Text component 2')
          .id('target_text2')
          .fontSize(18)
          .width('100%')
          .padding(12)
          .borderRadius(10)
          .borderWidth(1)
          .smartGestureShortcut({ action: GestureShortcut.PRIMARY, enabled: true, selectable: true })
          .onClick(() => {
            console.info('smartGesture click is triggered');
          })
      }.width('100%')
    }
    .layoutWeight(1)
    .width('100%')
    .height('100%')
    .padding(12)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/O0-jWdmLRt-JFtObD-h-bw/en-us_image_0000002828550737.png?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F609E06BC2F01AA04BF17CF5E436F9A872CFFB8A62F65A7A627EA4C602FEDD7)
