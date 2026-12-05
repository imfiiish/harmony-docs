---
title: "How do I turn on/off the flash?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-camera-13
fileName: faqs-camera-13
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Photos and Images > Camera"
updated: "2026-05-15 01:46:52"
---
# How do I turn on/off the flash?

Use [isFlashModeSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-flashquery#isflashmodesupported11) to check whether a flash mode is supported, and then use [setFlashMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-flash#setflashmode11) to set the flash mode.

Refer to the code snippet below.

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
