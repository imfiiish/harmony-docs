---
title: "如何实现相机关闭"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-camera-9
fileName: faqs-camera-9
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 拍照和图片 > 相机开发（Camera）"
updated: "2026-10-27 03:22:36"
---
# 如何实现相机关闭

实现相机关闭的参考代码如下：

```
// Stop the current session
  photoSession.stop();

// Release camera input stream
  cameraInput.close();

// Release preview output stream
  previewOutput.release();

// Release the photo output stream
  photoOutput.release();

// Release session
  photoSession.release();

// Session left blank
  photoSession = undefined;
```

#### 参考链接

[拍照实践(ArkTS)](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-shooting-case)
