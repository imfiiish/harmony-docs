---
title: "How do I disable the click gesture of the Toggle component while dragging?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-303
fileName: faqs-arkui-303
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:07"
---
# How do I disable the click gesture of the Toggle component while dragging?

You can use the **isDragging** state variable to distinguish between dragging and tapping operations, and disable the **toggleIsOn** state change during dragging. The sample code is as follows:

```
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct ToggleDrag {
  @State offsetX: number = 0;
  @State offsetY: number = 0;
  @State positionX: number = 0;
  @State positionY: number = 0;
  @State toggleIsOn: boolean = true;
  // Marks whether the current drag state is used to block click events
  private isDragging: boolean = false;

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center }) {
      Toggle({ type: ToggleType.Button, isOn: this.toggleIsOn }) {
        Text('Toggle')
      }
      .selectedColor(Color.Pink)
      // Onchange callback precedes onActionEnd
      .onChange((isOn: boolean) => {
        hilog.info(0x0000, 'TOGGLE_DRAG', 'xxx %{public}s', `onClick Toggle, isOn: ${isOn}`);
        console.info('isDragging======' + this.isDragging);
        if (isOn === this.toggleIsOn) {
          return;
        } else {
          this.toggleIsOn = isOn;
        }
        if (this.isDragging) {
          this.toggleIsOn = !this.toggleIsOn;
        }
      })
      .translate({ x: this.offsetX, y: this.offsetY })
      .gesture(
        PanGesture()
          .onActionStart(() => {
            this.isDragging = true;
          })
          .onActionUpdate((event: GestureEvent) => {
            this.offsetX = this.positionX + event.offsetX;
            this.offsetY = this.positionY + event.offsetY;
          })
          .onActionEnd(() => {
            this.positionX = this.offsetX;
            this.positionY = this.offsetY;
            this.isDragging = false;
          })
      )
    }
  }
}
```

The figure below shows the preview.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/ntqiZvkiRQ-H84eBY008Pg/en-us_image_0000002229758509.png?HW-CC-KV=V1&HW-CC-Date=20261205T130711Z&HW-CC-Expire=31536000000&HW-CC-Sign=1523FA9FD62A004B0695952C3DEE0ED2F608CCA0BB38BCF7BF4D5FBF798AA3B5)
