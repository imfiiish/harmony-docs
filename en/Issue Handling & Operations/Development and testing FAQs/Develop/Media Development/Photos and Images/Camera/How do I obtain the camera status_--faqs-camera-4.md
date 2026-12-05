---
title: "How do I obtain the camera status?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-camera-4
fileName: faqs-camera-4
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Photos and Images > Camera"
updated: "2026-05-15 01:46:49"
---
# How do I obtain the camera status?

Set a callback to obtain the camera status.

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

CameraStatus

**CameraStatus** is an enum that indicates the camera statuses.

**Reference**

[CameraStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#camerastatus)
