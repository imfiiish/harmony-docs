---
title: "如何设置仅文字输入的键盘，即屏蔽键盘中AI功能"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-492
fileName: faqs-arkui-492
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:43"
---
# 如何设置仅文字输入的键盘，即屏蔽键盘中AI功能

简单键盘是不具有任何智能功能的键盘。在EntryAbility.ets文件的onWindowStageCreate方法中调用[inputMethod.setSimpleKeyboardEnabled](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inputmethod#inputmethodsetsimplekeyboardenabled20)(true)，即可启用简单键盘模式。相关代码如下：

```
onWindowStageCreate(windowStage: window.WindowStage): void {
  // Main window is created, set main page for this ability
  hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onWindowStageCreate');
  AppStorage.setOrCreate('windowStage',windowStage);

  windowStage.loadContent('pages/Index', (err) => {
    if (err.code) {
      hilog.error(DOMAIN, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err));
      return;
    }
    hilog.info(DOMAIN, 'testTag', 'Succeeded in loading the content.');
    // Settings Simple Keyboard
    let enable: boolean = true;
    inputMethod.setSimpleKeyboardEnabled(enable);
  });
}
```
