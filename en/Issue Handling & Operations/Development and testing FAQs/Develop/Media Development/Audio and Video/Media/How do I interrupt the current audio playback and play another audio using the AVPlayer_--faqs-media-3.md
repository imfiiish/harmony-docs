---
title: "How do I interrupt the current audio playback and play another audio using the AVPlayer?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-media-3
fileName: faqs-media-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Audio and Video > Media"
updated: "2026-05-15 01:46:48"
---
# How do I interrupt the current audio playback and play another audio using the AVPlayer?

Call [reset()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#reset9) to interrupt the current audio, and then switch the audio source. Because **reset()** is asynchronous, add **await** in the **reset()** statement.
