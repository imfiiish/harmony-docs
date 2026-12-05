---
title: "How do I listen for recordings?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-audio-5
fileName: faqs-audio-5
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Audio and Video > Audio"
updated: "2026-05-15 01:46:49"
---
# How do I listen for recordings?

Audio-related listening of the system is implemented in **AudioStreamManager**. You can call **on(type: 'audioCapturerChange', callback: Callback<AudioCapturerChangeInfoArray>): void** to listen for audio capturer changes. For details, see [on('audioCapturerChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiostreammanager#onaudiocapturerchange9).
