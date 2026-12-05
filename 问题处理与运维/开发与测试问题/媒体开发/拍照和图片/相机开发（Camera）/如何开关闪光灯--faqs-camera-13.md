---
title: "如何开关闪光灯"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-camera-13
fileName: faqs-camera-13
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 拍照和图片 > 相机开发（Camera）"
updated: "2026-10-27 03:22:36"
---
# 如何开关闪光灯

使用[isFlashModeSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-flashquery#isflashmodesupported11)方法检测设备是否支持需要设置的闪光灯模式后，使用[setFlashMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-flash#setflashmode11)设置闪光灯模式。

参考代码：

```
setFlash(captureSession: camera.PhotoSession,flashMode: camera.FlashMode) {
  if (captureSession != null) {
    let focusModeStatus: boolean = captureSession?.isFlashModeSupported(flashMode);
    if (focusModeStatus) {
      captureSession.setFlashMode(flashMode);
    }
  }
}
```
