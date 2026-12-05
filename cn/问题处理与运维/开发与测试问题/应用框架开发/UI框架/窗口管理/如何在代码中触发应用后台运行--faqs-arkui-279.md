---
title: "如何在代码中触发应用后台运行"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-279
fileName: faqs-arkui-279
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 窗口管理"
updated: "2026-10-27 10:01:33"
---
# 如何在代码中触发应用后台运行

[minimize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#minimize11)方法提供该能力。若主窗口调用，可以将窗口最小化，并支持在Dock栏中还原。若子窗口调用，可以将窗口隐藏。

参考代码如下：

在EntryAbility.ets的onWindowStageCreate回调中全局保存windowStage：

```
AppStorage.setOrCreate('context',windowStage);
```

在页面中获取windowStage并调用方法实现最小化：

```
import { window } from '@kit.ArkUI';

@Component
export struct BackgroundExecution {
  @State message: string = 'Run in the background';

  build() {
    Column() {
      Button(this.message)
        .width('40%')
        .onClick(() => {
          let windowStage = AppStorage.get('context') as window.WindowStage;
          if (windowStage) {
            // It can be minimized when it is the main window and hidden when it is a sub-window.
            windowStage.getMainWindowSync().minimize();
          }
        })
    }
    .height('100%')
    .width('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```
