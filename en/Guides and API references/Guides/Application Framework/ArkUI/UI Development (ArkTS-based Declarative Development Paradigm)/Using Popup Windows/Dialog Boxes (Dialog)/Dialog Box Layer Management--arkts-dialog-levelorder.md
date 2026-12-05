---
title: "Dialog Box Layer Management"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-dialog-levelorder
fileName: arkts-dialog-levelorder
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Popup Windows > Dialog Boxes (Dialog)"
updated: "2026-12-02 11:51:59"
---
# Dialog Box Layer Management

By default, ArkUI dialog box nodes are directly mounted on the root node in ascending order of their levels. Under the root node, dialog box nodes with higher levels are displayed above those with lower levels. A newly created dialog box node is inserted at the position corresponding to its level, and dialog box nodes at the same level are mounted in the order of creation.

Since API version 18, you can set the [levelOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#basedialogoptions11) parameter to manage the display sequence of dialog boxes. This lets you control which dialog box appears on top of others.

#### Constraints

Currently, [openCustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-uicontext-custom-dialog), [CustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-custom-dialog), [AlertDialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-fixes-style-dialog#alert-dialog-box-alertdialog), [ActionSheet](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-fixes-style-dialog#action-sheet-actionsheet), and [showDialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-fixes-style-dialog#common-dialog-box-showdialog) support managing dialog box levels through the levelOrder parameter.

Dialog box layer management does not support subwindow scenarios. If **showInSubWindow** is set to **true**, the **levelOrder** parameter has no effect, and the display sequence of dialog boxes cannot be dynamically updated.

#### Creating Dialog Boxes at Different Levels

For details about the variables, see [Sample Code](#sample-code).

1. Initialize a dialog box content area with a **Text** component.
  ```
  @Builder
  normalCustomDialog(index: number) {
    Column() {
      // Configure the resource whose name is 'open_normal_dialog' and value is a non-empty string in the resources\base\element\string.json file.
      Text(this.getUIContext().getHostContext()?.resourceManager.getStringByNameSync('open_normal_dialog') as string +
        index).fontSize(30)
    }.height(400).padding(5).justifyContent(FlexAlign.SpaceBetween)
  }
  ```
2. Initialize another dialog box content area with a button to open a common dialog box: In the click event, call the [getPromptAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getpromptaction) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain a [PromptAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction) object. Then, use this object to call the [openCustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#opencustomdialog12-1) API and set the [levelOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#basedialogoptions11) parameter to **0** to create a normal-level dialog box.
  ```
  @Builder
  topCustomDialog() {
    Column() {
      // Replace $r('app.string.top_dialog') with the actual resource file. In this example, the value in the resource file is "I am a top-level dialog box."
      Text($r('app.string.top_dialog')).fontSize(30)
      Row({ space: 50 }) {
        // Replace $r('app.string.open_dialog') with the actual resource file. In this example, the value in the resource file is "Open Normal Dialog Box."
        Button($r('app.string.open_dialog'))
          .onClick(() => {
            this.getUIContext().getPromptAction().openCustomDialog({
              builder: () => {
                this.normalCustomDialog(this.dialogIndex);
              },
              levelOrder: LevelOrder.clamp(0),
            })
              .catch((err: BusinessError) => {
                hilog.error(DOMAIN, 'dialogBoxLayer', 'openCustomDialog error: ' + err.code + ' ' + err.message);
              });
            this.dialogIndex++;
          })
      }
    }.height(200).padding(5).justifyContent(FlexAlign.SpaceBetween)
  }
  ```
3. Create a top-level dialog box: In the click event, call the [getPromptAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getpromptaction) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain a [PromptAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction) object. Then, use this object to call the [openCustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#opencustomdialog12-1) API and set the [levelOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#basedialogoptions11) parameter to **100000** to create a top-level dialog box.
  ```
  this.getUIContext().getPromptAction().openCustomDialog({
    builder: () => {
      this.topCustomDialog();
    },
    levelOrder: LevelOrder.clamp(100000)
  }).catch((err: BusinessError) => {
    hilog.error(DOMAIN, 'dialogBoxLayer', 'openCustomDialog error: ' + err.code + ' ' + err.message);
  });
  ```

#### Sample Code

```
import { LevelOrder } from '@kit.ArkUI';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const INDEX: number = 0;
const DOMAIN = 0x0000;

@Entry
@Component
export struct DialogBoxLayer {
  @StorageLink('dialogIndex') dialogIndex: number = INDEX;

  @Builder
  normalCustomDialog(index: number) {
    Column() {
      // Configure the resource whose name is 'open_normal_dialog' and value is a non-empty string in the resources\base\element\string.json file.
      Text(this.getUIContext().getHostContext()?.resourceManager.getStringByNameSync('open_normal_dialog') as string +
        index).fontSize(30)
    }.height(400).padding(5).justifyContent(FlexAlign.SpaceBetween)
  }

  @Builder
  topCustomDialog() {
    Column() {
      // Replace $r('app.string.top_dialog') with the actual resource file. In this example, the value in the resource file is "I am a top-level dialog box."
      Text($r('app.string.top_dialog')).fontSize(30)
      Row({ space: 50 }) {
        // Replace $r('app.string.open_dialog') with the actual resource file. In this example, the value in the resource file is "Open Normal Dialog Box."
        Button($r('app.string.open_dialog'))
          .onClick(() => {
            this.getUIContext().getPromptAction().openCustomDialog({
              builder: () => {
                this.normalCustomDialog(this.dialogIndex);
              },
              levelOrder: LevelOrder.clamp(0),
            })
              .catch((err: BusinessError) => {
                hilog.error(DOMAIN, 'dialogBoxLayer', 'openCustomDialog error: ' + err.code + ' ' + err.message);
              });
            this.dialogIndex++;
          })
      }
    }.height(200).padding(5).justifyContent(FlexAlign.SpaceBetween)
  }

  build() {
    NavDestination() {
      Row() {
        Column({ space: 5 }) {
          // Replace $r('app.string.click_dialog') with the actual resource file. In this example, the value in the resource file is "Show Dialog Box."
          Button($r('app.string.click_dialog'))
            .fontSize(20)
            .onClick(() => {
              this.getUIContext().getPromptAction().openCustomDialog({
                builder: () => {
                  this.topCustomDialog();
                },
                levelOrder: LevelOrder.clamp(100000)
              }).catch((err: BusinessError) => {
                hilog.error(DOMAIN, 'dialogBoxLayer', 'openCustomDialog error: ' + err.code + ' ' + err.message);
              });
            })
        }.width('100%')
      }
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/cAsYdkcPQCSGw6EzHfmaig/en-us_image_0000002828549143.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5C40EE5A99E04885C1103EC4C80801DD0E5AFF64B075807AB13D3BD68FE61F7)
