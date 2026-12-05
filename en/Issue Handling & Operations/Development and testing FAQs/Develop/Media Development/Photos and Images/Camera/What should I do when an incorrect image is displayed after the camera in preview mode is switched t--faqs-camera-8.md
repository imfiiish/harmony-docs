---
title: "What should I do when an incorrect image is displayed after the camera in preview mode is switched to the background and then switched back?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-camera-8
fileName: faqs-camera-8
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Photos and Images > Camera"
updated: "2026-05-15 01:46:50"
---
# What should I do when an incorrect image is displayed after the camera in preview mode is switched to the background and then switched back?

After the switching from the background to the foreground, you must re-initialize the camera. After the application is switched to the background, all camera resources are reclaimed.

**Reference**

[Practices for Camera Recovery from the Background (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-background-recovery)
