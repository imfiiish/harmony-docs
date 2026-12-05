---
title: "How do I set the camera focal length?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-camera-3
fileName: faqs-camera-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Photos and Images > Camera"
updated: "2026-05-15 01:46:48"
---
# How do I set the camera focal length?

1. Check whether the camera is a front camera. A front camera does not support focal length setting.
2. Use getZoomRatioRange to obtain the focal length range supported by the device.
3. Check whether the target focal length is within the range obtained. If yes, call setZoomRatio to set the focal length.

**Reference**

[getZoomRatioRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-zoomquery#getzoomratiorange11), [setZoomRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-zoom#setzoomratio11)
