---
title: "Content Modifier (ContentModifier)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-attributes-content-modifier
fileName: arkts-common-attributes-content-modifier
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Customization Capabilities > Modifier"
updated: "2026-12-02 11:51:35"
---
# Content Modifier (ContentModifier)

**ContentModifier** allows you to customize the content area of supported components. For example, you can display a star inside a **Checkbox** component.

Currently, the following components support **ContentModifier**: [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button), [Checkbox](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkbox), [DataPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datapanel), [TextTimer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-texttimer), [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider), [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select), [Rating](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-rating), [Radio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio), [Gauge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-gauge), [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle), [TextClock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textclock).

The following example shows how to use **ContentModifier** to replace the default check box with a pentagon shape. When the check box is selected, a red triangle appears inside the pentagon and the title updates to **selected**. When the check box is deselected, the triangle disappears and the title changes to **not selected**.

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { resourceManager } from '@kit.LocalizationKit';

const DOMAIN = 0x0000;
// xxx.ets
class MyCheckboxStyle implements ContentModifier<CheckBoxConfiguration> {
  public selectedColor: Color = Color.White;

  constructor(selectedColor: Color) {
    this.selectedColor = selectedColor;
  }

  applyContent(): WrappedBuilder<[CheckBoxConfiguration]> {
    return wrapBuilder(buildCheckbox);
  }
}

@Builder
function buildCheckbox(config: CheckBoxConfiguration) {
  Column({ space: 10 }) {
    Text() {
      Span(config.name)
      // Replace $r('app.string.checked_context') with the actual resource file. In this example, the value in the resource file is "selected."
      // Replace $r('app.string.unchecked_context') with the actual resource file. In this example, the value in the resource file is "unselected."
      Span(config.selected ? $r('app.string.checked_context') : $r('app.string.unchecked_context'))
    }
    Shape() {
      // Pentagon check box style
      Path()
        .width(200)
        .height(60)
        .commands('M100 0 L0 100 L50 200 L150 200 L200 100 Z')
        .fillOpacity(0)
        .strokeWidth(3)
      // Red triangle pattern style
      Path()
        .width(10)
        .height(10)
        .commands('M50 0 L100 100 L0 100 Z')
        .visibility(config.selected ? Visibility.Visible : Visibility.Hidden)
        .fill(config.selected ? (config.contentModifier as MyCheckboxStyle).selectedColor : Color.Black)
        .stroke((config.contentModifier as MyCheckboxStyle).selectedColor)
        .margin({ left: 11, top: 10 })
    }
    .width(300)
    .height(200)
    .viewPort({
      x: 0,
      y: 0,
      width: 310,
      height: 310
    })
    .strokeLineJoin(LineJoinStyle.Miter)
    .strokeMiterLimit(5)
    .onClick(() => {
      // Trigger the check box state change upon click.
      if (config.selected) {
        config.triggerChange(false);
      } else {
        config.triggerChange(true);
      }
    })
    .margin({ left: 150 })
  }
}

@Entry
@Component
struct Index {
  private resmg: resourceManager.ResourceManager | undefined = this.getUIContext().getHostContext()?.resourceManager
  build() {
    Row() {
      Column() {
        // Selected and unselected buttons
        // Replace $r('app.string.checkbox_status') with the actual resource file. In this example, the value in the resource file is "Check box status."
        Checkbox({ name: this.resmg?.getStringSync($r('app.string.checkbox_status').id), group: 'checkboxGroup' })
          .select(true)
          .contentModifier(new MyCheckboxStyle(Color.Red))
          .onChange((value: boolean) => {
            hilog.info(DOMAIN, 'testTag', 'Checkbox change is' + value);
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/cU73x04wReG7-dWyAHS1rQ/en-us_image_0000002800269340.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=C25EAB776B81BC297FC46D92CDA9B3F3C589AC1EFC967BE7D2C1A2E0F9272A1A)
