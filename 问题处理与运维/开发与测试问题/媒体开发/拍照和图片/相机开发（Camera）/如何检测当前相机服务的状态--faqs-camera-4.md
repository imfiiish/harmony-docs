---
title: "如何检测当前相机服务的状态"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-camera-4
fileName: faqs-camera-4
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 拍照和图片 > 相机开发（Camera）"
updated: "2026-10-27 03:22:35"
---
# 如何检测当前相机服务的状态

设置状态回调以返回相机状态。

```
import { camera } from '@kit.CameraKit';
import { BusinessError } from '@kit.BasicServicesKit';
const context = AppStorage.get("context") as UIContext;
let cameraManager = camera.getCameraManager(context.getHostContext()!);
cameraManager.on('cameraStatus', (err: BusinessError, cameraStatusInfo: camera.CameraStatusInfo) => {
  console.log(`camera : ${cameraStatusInfo.camera.cameraId}`);
  console.log(`status: ${cameraStatusInfo.status}`);
});
```

相机状态：CameraStatus

CameraStatus是一个枚举，表示相机状态。

#### 参考链接

[CameraStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-e#camerastatus)
