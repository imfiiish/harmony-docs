---
title: "Class (BaseGestureHandlingProposal)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-basegesturehandlingproposal
fileName: arkts-apis-uicontext-basegesturehandlingproposal
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > @ohos.arkui.UIContext (UIContext)"
updated: "2026-12-02 12:00:19"
---
# Class (BaseGestureHandlingProposal)

Base class for smart gesture handling. When the [registerMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-smartgesturecontroller#registermonitor) API is used to dynamically customize smart gesture behaviors, the callback parameter is an instance of a specific subclass type.

**Since**: 26.0.0

#### Properties

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| action | [SmartGestureAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#smartgestureaction) | No | No | Final action executed by the smart gesture. |
| operateIntention | [OperateIntention](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#operateintention) | No | No | Underlying operation intention of the smart gesture. |

**Example**

This example demonstrates how to obtain smart gesture handling information from BaseGestureHandlingProposal in the smart gesture listening callback. For the complete example, see [Example 1: Enabling Smart Gestures and Customizing Action Handling](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-smartgesturecontroller#example-1-enabling-smart-gestures-and-customizing-action-handling).

```
import {
  BaseGestureHandlingProposal, GestureHandlingResolution,
} from '@kit.ArkUI';

@Entry
@Component
struct SmartGestureControllerExample {
  private controller = this.getUIContext().getSmartGestureController();
  private smartGestureMonitor = (proposal: BaseGestureHandlingProposal) => {
    console.info('smartGesture action is ', proposal.action, ', operateIntention is ', proposal.operateIntention);
    return new GestureHandlingResolution(true);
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
        Text('Text component')
          .id('target_text')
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/GU3xpK-TSpqsL-_hxYTEIA/en-us_image_0000002828550735.png?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB56AE1EF1611AE28E4BD00130F8435B930C47F2C54ECAEE343B6DCCF18CA42E)
