---
title: "What should I do if some videos cannot be played properly on the Emulator?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-37
fileName: faqs-app-running-37
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Running Your App"
updated: "2026-05-15 01:46:35"
---
# What should I do if some videos cannot be played properly on the Emulator?

**Symptom**

When the Emulator is playing a video, sometimes the video has sound but no image, or frame freezing occurs.

**Solution**

The Emulator supports only RGBA pixel display, so ensure that the video decoding format is correct. In addition, the Emulator supports only software decoding. If the video decoder depends on hardware decoding, the video may fail to be played properly.
