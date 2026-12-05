---
title: "How do I disable the camera?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-camera-9
fileName: faqs-camera-9
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Photos and Images > Camera"
updated: "2026-05-15 01:46:51"
---
# How do I disable the camera?

Refer to the sample code below:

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

**Reference**

[Photo Capture Practices (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-shooting-case)
