---
title: "Are there any restrictions on the screen recording frame rate? How do I set the maximum frame rate?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-media-8
fileName: faqs-media-8
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Audio and Video > Media"
updated: "2026-05-15 01:46:51"
---
# Are there any restrictions on the screen recording frame rate? How do I set the maximum frame rate?

You can call **OH_AVScreenCapture_SetMaxVideoFrameRate()** to set the maximum frame rate during screen recording. The actual frame rate is limited by the device capability. For details, see [Setting the Maximum Frame Rate During Screen Recording](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_setmaxvideoframerate). The screen recording frame rate must meet the encoding and decoding specifications. For details, see [Setting the Correct Video Frame Rate](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/obtain-supported-codecs#setting-the-correct-video-frame-rate).
