---
title: "大写字母键无效"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-input-1
fileName: faqs-input-1
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 多模输入（Input）"
updated: "2026-10-27 03:22:17"
---
# 大写字母键无效

#### 问题现象

按下外接键盘CapsLock键，输入字母不是大写而是小写。

#### 背景知识

- 多设备交互：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/Pw4-gSPPT6eSFQS4YNy_gA/zh-cn_image_0000002628614390.png?HW-CC-KV=V1&HW-CC-Date=20261205T121441Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B09467D098460356BB254F301698933B74C60A12A4EDF038CF2C42D4FD51ADE)
  - inputDevice.setFunctionKeyEnabled：设置功能键（如：CapsLock键）使能状态。使用Promise异步回调。

#### 问题定位

根据Hilog日志定位，查看日志关键字CapsLockState，日志CapsLockState为false，判断应用未使能CapsLock键。

```
A000FF/i.hmos.inputmethod:inputMethod/HMKeyboard_HardwareInputManager: onInputStart. check result currentCapsLockState: false, this.subType?.id: InputEnLowerService
```

#### 分析结论

应用未使能CapsLock键。

#### 修改建议

参考以下代码使能CapsLock键：

```
import { inputDevice } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct SetKeyEnabled {
  aboutToAppear() {
    try {
      inputDevice.setFunctionKeyEnabled(inputDevice.FunctionKey.CAPS_LOCK, true).then(() => {
        console.info(`Set capslock state success`);
      }).catch((error: BusinessError) => {
        console.error(`Set capslock state failed`, error);
      });
    } catch (error) {
      console.error(`Set capslock enable error`);
    }
  }

  build() {
    Row() {
      TextInput()
    }
    .height('100%')
    .width('100%')
    .padding(16);
  }
}
```
