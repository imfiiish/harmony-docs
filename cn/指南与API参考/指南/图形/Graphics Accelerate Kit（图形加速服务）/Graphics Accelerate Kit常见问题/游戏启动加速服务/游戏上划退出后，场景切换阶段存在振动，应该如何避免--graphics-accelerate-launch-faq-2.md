---
title: "游戏上划退出后，场景切换阶段存在振动，应该如何避免"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/graphics-accelerate-launch-faq-2
fileName: graphics-accelerate-launch-faq-2
lang: cn
section: "指南与API参考 > 指南 > 图形 > Graphics Accelerate Kit（图形加速服务） > Graphics Accelerate Kit常见问题 > 游戏启动加速服务"
updated: "2026-11-30 07:05:05"
---
# 游戏上划退出后，场景切换阶段存在振动，应该如何避免

开发步骤如下：

1. 通过globalThis定义全局作用域的变量isCacheStatus，在onCreate生命周期函数中赋值false，[isLaunchMirrorEnabled](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/graphics-accelerate-launchacceleration#islaunchmirrorenabled)接口返回true时赋值true。
2. 在函数[startVibration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-vibrator#vibratorstartvibration9)前增加isCacheStatus校验，若当前处于缓存态，则不进行振动操作。

以团结工程为例，修改如下：

```
// TuanjiePlayerAbilityBase.ets
import { launchAcceleration } from '@kit.GraphicsAccelerateKit';
onCreate(): void {
  globalThis.isCacheStatus = false;
  // ......
}
onWindowStageWillDestroy(): void {
  if (launchAcceleration.isLaunchMirrorEnabled()) {
    globalThis.isCacheStatus = true;
    // ......
  }
}

// TuanjieVibrate.ets
static vibrate(vibrateMs: number) {
  if (globalThis.isCacheStatus) {
    console.info('globalThis.isCacheStatus true, vibration returned.');
    return;
  }
  // ......
}
```
